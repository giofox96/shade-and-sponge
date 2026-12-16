// Interface language (user, 14 Dec): English (source), Spanish, Catalan.
// The components stay in English; this layer swaps the visible text in the DOM after Vue renders it, from one
// dictionary (i18n_strings.json: English -> [es, ca]). Keys with § are templates (§ = any number or name).
// Text it does not know (species, place names, data) stays as it is.
import { ref } from 'vue'
import DICT from './i18n_strings.json'

const LANGS = ['en', 'es', 'ca']
const saved = (() => { try { return localStorage.getItem('lang') } catch { return null } })()
// first visit (user, 16 Dec): Catalan or Spanish among the browser's languages, then its time zone (Spain -> Spanish), else English
function guess() {
  try {
    for (const l of navigator.languages || [navigator.language]) {
      const c = (l || '').slice(0, 2).toLowerCase()
      if (c === 'ca' || c === 'es') return c
    }
    if (Intl.DateTimeFormat().resolvedOptions().timeZone === 'Europe/Madrid') return 'es'
  } catch { /* no navigator */ }
  return 'en'
}
export const lang = ref(LANGS.includes(saved) ? saved : guess())

const ATTRS = ['title', 'placeholder', 'aria-label', 'alt']
const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
const exact = new Map(), patterns = [], parts = []
for (const [en, tr] of Object.entries(DICT)) {
  if (en.includes('§')) {
    const re = new RegExp('^' + en.split('§').map(esc).join('(.*?)') + '$', 's')
    patterns.push([re, tr])
  } else {
    exact.set(en, tr)
    if (en.length >= 6) parts.push([new RegExp((/^[A-Za-z]/.test(en) ? '(^|[^A-Za-z])' : '()') + esc(en) + (/[A-Za-z]$/.test(en) ? '(?![A-Za-z])' : ''), 'g'), tr])
  }
}
parts.sort((a, b) => b[0].source.length - a[0].source.length)   // longest fragments first

function translate(s, k) {
  const t = s.trim()
  if (!t) return s
  const lead = s.slice(0, s.indexOf(t)), tail = s.slice(s.indexOf(t) + t.length)
  if (exact.has(t)) return lead + exact.get(t)[k] + tail
  for (const [re, tr] of patterns) {
    const m = t.match(re)
    if (m) { let i = 1; return lead + tr[k].replace(/§/g, () => translate(m[i++] ?? '', k)) + tail }   // the pieces too
  }
  let out = s                                       // text with numbers between fixed fragments
  for (const [re, tr] of parts) out = out.replace(re, (_, pre) => pre + tr[k])
  return out
}

const orig = new WeakMap()                          // node -> English text (or attribute -> English value)
let busy = false
function doText(n, k) {
  const cur = n.nodeValue
  const o = orig.get(n)
  // Vue rewrote the node since we translated it: the new value is English again
  const en = o && (o.out === cur) ? o.en : cur
  const out = k < 0 ? en : translate(en, k)
  orig.set(n, { en, out })
  if (out !== cur) n.nodeValue = out
}
function doAttrs(el, k) {
  let o = orig.get(el)
  if (!o) { o = {}; orig.set(el, o) }
  for (const a of ATTRS) {
    if (!el.hasAttribute(a)) continue
    const cur = el.getAttribute(a)
    const en = o[a] && o[a].out === cur ? o[a].en : cur
    const out = k < 0 ? en : translate(en, k)
    o[a] = { en, out }
    if (out !== cur) el.setAttribute(a, out)
  }
}
function walk(root) {
  const k = LANGS.indexOf(lang.value) - 1           // -1 = English: restore
  if (root.nodeType === 3) return doText(root, k)
  if (root.nodeType !== 1) return
  if (root.closest?.('[data-noi18n]')) return
  doAttrs(root, k)
  const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT, {
    acceptNode: (n) => (n.nodeType === 1 && (n.tagName === 'SCRIPT' || n.tagName === 'STYLE' || n.hasAttribute('data-noi18n'))
      ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT),
  })
  for (let n = w.nextNode(); n; n = w.nextNode()) n.nodeType === 3 ? doText(n, k) : doAttrs(n, k)
}

export function startI18n() {
  const run = (fn) => { if (busy) return; busy = true; try { fn() } finally { busy = false } }
  new MutationObserver((ms) => run(() => {
    if (lang.value === 'en' && !ms.length) return
    for (const m of ms) {
      if (m.type === 'characterData') walk(m.target)
      else if (m.type === 'attributes') walk(m.target.nodeType === 1 ? m.target : m.target.parentNode)
      else m.addedNodes.forEach(walk)
    }
  })).observe(document.body, { subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: ATTRS })
  run(() => walk(document.body))
}

export function setLang(l) {
  lang.value = l
  try { localStorage.setItem('lang', l) } catch { /* private mode */ }
  document.documentElement.lang = l
  walk(document.body)
}
