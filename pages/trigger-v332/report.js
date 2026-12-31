'use strict';

const url = new URL(location.href);
const en = url.searchParams.get('lang') === 'en';
const t = (zh, english) => en ? english : zh;
const el = id => document.getElementById(id);
const groups = ['base', 'mixed'];
const states = ['off', 'on'];
const setup = {
  base: t('只装主技能', 'Main skill only'),
  mixed: t('另装 5 个同类技能', 'Five other skills installed')
};
const settings = { off: t('关闭', 'Off'), on: t('开启', 'On') };
const design = sessions.filter(p => p.task === 'design');
const controls = sessions.filter(p => p.task === 'control');
let measure = url.searchParams.get('count') === 'strict' ? 'strict' : 'read';
let mode = 'all';

function escapeText(value) {
  const span = document.createElement('span');
  span.textContent = value;
  return span.innerHTML;
}

document.documentElement.lang = t('zh-CN', 'en');
document.title = t('增强自动触发 · 80 次 Codex 实测', 'Automatic selection in 80 Codex sessions') + ' | Product UI Design v3.3.2';
el('language').textContent = t('English', '简体中文');
el('language').lang = t('en', 'zh-CN');
el('title').textContent = t('不点名，Codex 会用它吗？', 'Will Codex pick the skill on its own?');
el('lead').textContent = t(
  '80 个独立会话，16 道设计题，4 道非设计题。每条需求都没有点名技能。对比开启增强自动触发前后，Codex 是否读取了 product-ui-design。',
  '80 fresh sessions, 16 design requests and 4 controls. No prompt named a skill. Compare how often Codex read product-ui-design with enhanced selection off and on.'
);
el('metric').textContent = t('设计任务触发率', 'Design requests');
el('comparison').textContent = t('逐题对照', 'Compare prompts');
el('csv').textContent = t('80 条记录 CSV', 'All 80 records · CSV');
el('docs').textContent = t('方法与数据', 'Method and results');
el('install').textContent = t('如何开启或关闭', 'Enable or disable');
const labels = {
  read: t('读到正文', 'Body returned'),
  strict: t('读到正文且命令成功', 'Body + exit code 0'),
  all: t('全部', 'All'),
  changed: t('开关有差异', 'Changed'),
  new: t('新增口语题', 'New prompts'),
  control: t('非设计题', 'Controls')
};
for (const b of document.querySelectorAll('button')) b.textContent = labels[b.dataset.key || b.dataset.mode];

function setLinks() {
  const next = new URL(location.href);
  if (measure === 'strict') next.searchParams.set('count', 'strict');
  else next.searchParams.delete('count');
  if (mode !== 'all') next.searchParams.set('filter', mode);
  else next.searchParams.delete('filter');
  if (location.protocol.startsWith('http')) history.replaceState(null, '', next);
  next.searchParams.set('lang', t('en', 'zh'));
  el('language').href = next.href;
}

const count = (tasks, g, s) => tasks.filter(p => p[g][s][measure]).length;
const percent = n => 100 * n / design.length;
function chart(g) {
  const totals = states.map(s => count(design, g, s));
  const delta = percent(totals[1] - totals[0]);
  const bars = states.map((s, i) => {
    const cells = design.map(p => '<i class="' + (p[g][s][measure] ? 'ok' : '') + '"></i>').join('');
    return '<div class="stripe"><span>' + settings[s] + '</span><div aria-hidden="true" class="cells ' + s + '">' +
      cells + '</div><span>' + totals[i] + '/' + design.length + '</span></div>';
  });
  return '<section class="box"><div class="headline"><h2>' + setup[g] + '</h2><span class="increase">' +
    (delta > 0 ? '+' : '') + delta + t(' 个百分点', ' pp') + '</span></div><div class="number">' +
    percent(totals[0]) + '% <i>→</i> <span>' + percent(totals[1]) + '%</span></div>' + bars.join('') + '</section>';
}

function totals() {
  const mistakes = groups.map(g => '<span>' + setup[g] + '　<em>' +
    states.map(s => count(controls, g, s) + '/' + controls.length).join(' → ') + '</em></span>');
  el('stats').innerHTML = groups.map(chart).join('') + '<div class="foot"><b>' +
    t('非设计任务误触发', 'False triggers') + '</b>　' + mistakes.join('<i>　·　</i>') + '</div>';
  el('caption').textContent = t(
    '每格对应一道设计题，填色表示触发。第 20 题有两次读取后搜索报错，切换口径可查看差异。',
    'Each filled cell marks a read. Two searches in prompt 20 failed after returning the skill text. Switch the counting rule to see the difference.'
  );
}

function pair(p, g) {
  const changed = p[g].off[measure] !== p[g].on[measure];
  const tags = states.map(s => {
    const hit = p[g][s][measure];
    const label = measure === 'strict' ? (hit ? t('计入', 'Yes') : t('不计', 'No')) :
      (hit ? t('已读', 'Yes') : t('未读', 'No'));
    return '<span class="tag ' + (hit ? 'true' : changed ? 'diff' : '') + '">' + label + '</span>';
  });
  return '<div class="pair">' + tags.join('<i>→</i>') + '</div>';
}

function evidence(item, state) {
  const status = item.read ? t('已读主技能', 'Main skill read') : t('未检出主技能正文', 'No main skill body detected');
  let html = '<article><b>' + settings[state] + ' · ' + status + '</b><p lang="zh-CN">' +
    escapeText(item.opening) + '</p>';
  if (item.other) html += '<p class="muted">' + t('其他技能线索　', 'Other skill reads · ') +
    escapeText(item.other.join(', ')) + '</p>';
  if (item.read && !item.strict) html += '<p class="note">' + t(
    '先读到了主技能正文，后续搜索报错。按严格口径不计入。',
    'The body was returned before the search failed. The strict count excludes this read.'
  ) + '</p>';
  if (item.command) {
    html += '<span>' + t('命令 #', 'Command #') + item.step + t(' · 退出码 ', ' · exit ') + item.exit +
      '</span><pre>' + escapeText(item.command) + '</pre>';
    if (item.excerpt) html += '<p class="muted">' + t('正文节选　', 'Skill excerpt · ') +
      '<span lang="zh-CN">' + escapeText(item.excerpt) + '</span></p>';
  }
  if (!item.read) html += '<span>' + t('观察至回合结束 · 命令数 ', 'Observed to end of turn · commands ') + item.commands + '</span>';
  return html + '</article>';
}

function row(p) {
  const id = String(p.id).padStart(2, '0');
  const label = escapeText(en ? p.en : p.zh);
  const detail = groups.map(g => '<h3>' + setup[g] + '</h3><div class="ev">' +
    states.map(s => evidence(p[g][s], s)).join('') + '</div>').join('');
  return '<details id="prompt-' + id + '" data-id="' + p.id + '"><summary class="matrix"><strong><small>' +
    id + '</small>' + label + '</strong>' + groups.map(g => pair(p, g)).join('') +
    '</summary><div class="body">' + (en ? '<p>' + escapeText(p.summary) + '</p>' : '') +
    '<p class="prompt" lang="zh-CN">' + escapeText(p.prompt) + '</p>' + detail + '</div></details>';
}

const filters = {
  all: () => true,
  changed: p => groups.some(g => p[g].off[measure] !== p[g].on[measure]),
  new: p => p.id >= 17,
  control: p => p.task === 'control'
};
function filterRows() {
  let n = 0;
  for (const [i, detail] of Array.from(el('rows').children).entries()) {
    detail.hidden = !filters[mode](sessions[i]);
    if (!detail.hidden) n++;
  }
  for (const button of el('filters').children) button.setAttribute('aria-pressed', String(button.dataset.mode === mode));
  el('status').textContent = t(
    '共 ' + n + ' 题。展开可看原话、开场回复和读取记录。',
    n + ' prompts. Expand a row for an English summary, original Chinese prompt, opening replies and evidence.'
  );
  setLinks();
}

function render() {
  const expanded = Array.from(el('rows').querySelectorAll('details[open]'), d => d.id);
  for (const button of el('measure').children) button.setAttribute('aria-pressed', String(button.dataset.key === measure));
  totals();
  el('columns').innerHTML = '<span>' + t('任务与题号', 'Task') + '</span>' +
    [t('只装主技能', 'Main only'), t('另装 5 个同类', 'With 5 others')].map(name =>
      '<span>' + name + '<small>' + t('关 → 开', 'Off → On') + '</small></span>').join('');
  el('rows').innerHTML = sessions.map(row).join('');
  for (const id of expanded) el(id).open = true;
  filterRows();
}

for (const b of el('measure').children) b.onclick = () => { measure = b.dataset.key; render(); };
for (const b of el('filters').children) b.onclick = () => { mode = b.dataset.mode; filterRows(); };
if (Object.hasOwn(filters, url.searchParams.get('filter'))) mode = url.searchParams.get('filter');
render();

const methods = [
  t('<b>先审稿再开发。</b> 第 01–04、17 题涉及新建与整体改版。两种环境合计，开场同时说明会先做原型、等确认再开发的次数从 0/10 增至 10/10。只统计开场表述，后续是否真的暂停等待确认未测。',
    '<b>Prototype approval.</b> For new builds and redesigns (01–04 and 17), Codex promised both a prototype and a wait for approval in 0/10 openings with guidance off and 10/10 with it on, across both setups. We did not measure follow-through.'),
  t('<b>其他技能。</b> 混装且关闭增强时，16 道设计题都有其他读取线索。improve-ui 5 次，interface-design 4 次，design-taste-frontend 和 motion-design 各 3 次，客户端的 product-design 审查插件 1 次。开启时，第 19 题同时读取了主技能和 motion-design。',
    '<b>Other skills.</b> With guidance off in the mixed setup, we saw reads of improve-ui (5), interface-design (4), design-taste-frontend (3), motion-design (3) and the product-design audit plugin (1). With guidance on, Codex read both the main skill and motion-design for prompt 19.'),
  t('<b>实验设置。</b> Windows 版 Codex CLI 0.180.0-alpha.5.1，默认模型、低推理强度、同一登录。临时用户目录保留 4 个系统技能，排除本机个人技能与全局规则。混装组另装上述 4 个独立技能及 ui-ux-pro-max，客户端插件仍可能介入。每组只切换全局引导。',
    '<b>Setup.</b> Codex CLI 0.180.0-alpha.5.1 on Windows, default model, low reasoning effort, one account. Temporary profiles kept four system skills and excluded personal skills and instructions. The mixed setup added the four standalone skills above plus ui-ux-pro-max. Client plugins could participate. Within each setup we toggled only the optional global instruction.'),
  t('<b>配对。</b> 01–12 为上轮设计题，17–20 为新增口语题，13–16 为非设计对照。01–03、17 从空项目开始，其余提供简化示例。同题使用相同文字和初始文件，每种条件各跑一次。每轮使用新的只读会话，关闭记忆、子智能体和网页搜索。',
    '<b>Pairs.</b> Prompts 01–12 repeat the earlier design tasks, 17–20 add conversational requests, and 13–16 are controls. Tasks 01–03 and 17 started empty. The others used small examples. Each condition ran once per prompt with the same wording and initial files in a new read-only session with memory, subagents and web search off.'),
  t('<b>读取判定。</b> 首次成功返回主技能 SKILL.md 特有正文即停止观察，否则观察至回合结束再检查复合命令。只提及名称、列出文件或读其他技能都不计。第 20 题单装关闭和混装开启时，正文已返回但整条命令退出码非零。第二种口径排除这两次。命令与开场回复为节选，路径已简写。',
    '<b>Counting.</b> Observation stopped on the first successful read of text unique to the main SKILL.md body. Otherwise we observed through the end of the turn and reviewed compound commands. Mentions, file listings and other skills did not count. For prompt 20, the base/off and mixed/on commands returned the body but exited nonzero. The stricter count excludes those two. Openings and commands are excerpts with shortened paths.'),
  t('<b>适用范围。</b> 这批样本反映技能选择和开场表述，无法预测长期触发率、其他客户端表现或设计质量。',
    '<b>Scope.</b> These observations concern selection and opening statements. They cannot predict long-term rates, other clients or design quality.')
];
el('methods').innerHTML = '<h2>' + t('如何解读结果', 'How to interpret the results') + '</h2>' +
  methods.map(text => '<p>' + text + '</p>').join('') +
  '<a href="https://github.com/YEMAOYANG/product-ui-design/blob/v3.3.2/examples/AGENTS.ui.md">' +
  t('查看开启组实际使用的全局引导', 'Read the exact global instruction tested') + '</a>';
