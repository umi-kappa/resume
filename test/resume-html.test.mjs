import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { load } from 'cheerio';
import MarkdownIt from 'markdown-it';
import { renderResume } from '../scripts/resume-html.mjs';

const source = await readFile(new URL('../README.md', import.meta.url), 'utf8');
const updatedLine = source.match(/^\*最終更新日：.+\*$/m)[0];
const config = JSON.parse(await readFile(new URL('../pdf/config.json', import.meta.url), 'utf8'));

test('real manuscript: configured order, header fields, exclusions and clickable URLs', () => {
  const { body } = renderResume(source, config);
  const $ = load(body);
  assert.deepEqual($('h2').map((_, el) => $(el).text()).get(), [
    '職務要約', '活かせる経験・知識・技術', 'スキルレベル', '職務経歴', '個人開発', '技術発信', '自己PR',
  ]);
  assert.equal($('header strong').text(), '蔵下 雅之 / Masayuki Kurashita');
  assert.equal($('table.skills tbody tr').length, 19);
  assert.equal($('table.companies tbody tr').length, 5);
  assert.equal($('img').length, 2);
  assert.equal($('.image-row').length, 1);
  assert.ok($('header h1 + p.last-updated').text().includes(updatedLine.slice(1, -1)));
  assert.ok($('img').toArray().every(el => $(el).attr('src').startsWith('data:image/jpeg;base64,')));
  for (const text of ['English version', 'Codexで自動翻訳', 'LinkedIn', 'X (Twitter)']) {
    assert.ok(!$.text().includes(text), text);
  }
  assert.equal($('header a').length, 3);
  assert.equal($('a[href="https://github.com/umi-kappa/peak-rm"]').text(), 'PeakRM');
  assert.ok($.text().includes('第3刷となり、累計3,600部'));
});

const names = [...source.matchAll(/^## (.+)$/gm)].map(match => match[1]);

test('source order includes new sections and header text without a config edit', () => {
  const changed = source.replace('## 職務要約', '補足文。\n\n## 新セクション\n\n本文\n\n## 改名');
  const $ = load(renderResume(changed, config).body);
  assert.ok($('header').text().includes('補足文。'));
  assert.equal($('h2').first().text(), '新セクション');
  assert.equal($('h2').eq(1).text(), '改名');
});

test('invalid structure and incomplete explicit orders fail visibly', () => {
  assert.throws(() => renderResume('# Title', config), /Expected one document/);
  assert.throws(() => renderResume(source + '\n## 職務要約\n本文', config), /Duplicate section/);
  assert.throws(() => renderResume(source, { sections: [...names, '未登録'] }), /Missing section/);
  assert.throws(() => renderResume(source, { sections: names.slice(1) }), /Unregistered section/);
  assert.throws(() => renderResume(source, { sections: [...names, names[0]] }), /Invalid config/);
});

test('config controls order without rewriting selected prose', () => {
  const $ = load(renderResume(source, { ...config, sections: [...names].reverse() }).body);
  assert.deepEqual($('h2').map((_, el) => $(el).text()).get(), [...names].reverse());
  const normal = load(renderResume(source, config).body);
  assert.deepEqual($('section').map((_, el) => $(el).text()).get().reverse(), normal('section').map((_, el) => normal(el).text()).get());
});

test('future long prose, nested lists, tables, and inline formatting survive selection', () => {
  const long = '文章の追加・修正に対応する検証です。'.repeat(300);
  const extra = `\n### 追加した見出し\n\n${long}\n\n- 親項目\n  - **子項目**と[参照](https://example.com/)\n\n| 列A | 列B |\n|---|---|\n| 値A | 値B |\n`;
  const changed = source.replace('## 職務経歴', `${extra}\n## 職務経歴`);
  const $ = load(renderResume(changed, config).body);
  assert.ok($.text().includes(long));
  assert.ok($('li li strong').toArray().some(el => $(el).text() === '子項目'));
  assert.ok($('td').toArray().some(el => $(el).text() === '値B'));
});

test('active HTML and local links cannot reach the PDF browser', () => {
  assert.throws(() => renderResume(source.replace('## 職務経歴', '<script>alert(1)</script>\n\n## 職務経歴'), config), /Unsupported HTML/);
  assert.throws(() => renderResume(source.replace('https://github.com/umi-kappa)', './local-file)'), config), /absolute HTTP/);
});

test('all manuscript text, links and image descriptions survive, except the English notice', () => {
  const original = load(new MarkdownIt({ html: true, breaks: true }).render(source));
  original('p').filter((_, el) => original(el).find('a[href="./README.en.md"]').length).remove();
  const rendered = load(renderResume(source, config).body);
  // Compare the original fields after undoing display-only headers and line breaks.
  rendered('table.project').each((_, el) => {
    const table = rendered(el);
    table.find('.fields').replaceWith('期間 役割 担当範囲 開発環境 ');
    table.find('td:nth-child(3) br, td:nth-child(4) br').replaceWith('、');
    table.before(' ');
    table.after(' ');
  });
  const textParts = $ => $('body').text().split(/\s+/).filter(Boolean).sort();
  assert.deepEqual(textParts(rendered), textParts(original));
  const links = $ => $('a:not([href^="#"])').map((_, el) => $(el).attr('href')).get().sort();
  assert.deepEqual(links(rendered), links(original));
  assert.deepEqual(rendered('img').map((_, el) => rendered(el).attr('alt')).get(), original('img').map((_, el) => original(el).attr('alt')).get());
});

test('internal links resolve to the right headings in either order', () => {
  for (const sections of ['source', [...names].reverse()]) {
    const $ = load(renderResume(source, { sections }).body);
    const links = $('a[href^="#"]');
    assert.equal(links.length, 8);
    links.each((_, el) => assert.equal($($(el).attr('href')).text(), $(el).text()));
  }
  assert.throws(() => renderResume(source.replace('#自己pr)', '#missing)'), config), /Unknown heading link/);
});

test('missing dates, unsafe or missing image references fail', () => {
  assert.throws(() => renderResume(source.replace(updatedLine, ''), config), /last-updated/);
  for (const src of ['https://example.com/a.jpg', 'file:///tmp/a.jpg', './images/../README.md', 'data:image/png;base64,AA==', './images/book-ja.svg']) {
    assert.throws(() => renderResume(source.replace('./images/book-ja.jpg', src), config), /Invalid local image/);
  }
  assert.throws(() => renderResume(source.replace('./images/book-ja.jpg', './images/missing.jpg'), config), /Cannot read local image/);
  assert.throws(() => renderResume(`${source}\n\n${updatedLine}`, config), /last-updated/);
  const $ = load(renderResume(source.replace('width="400"', 'onerror="alert(1)" srcset="https://example.com/a.jpg" style="display:none"'), config).body);
  assert.equal($('img[onerror], img[srcset], img[style]').length, 0);
});

test('project tables map every field and the opening paragraph to the correct column', () => {
  const $ = load(renderResume(source, config).body);
  const original = load(new MarkdownIt({ html: true }).render(source));
  const lists = original('ul').filter((_, el) => original(el).find('strong').first().text() === '期間');
  assert.ok(lists.length > 0);
  assert.equal($('table.project').length, lists.length);
  $('table.project').each((i, el) => {
    const list = lists.eq(i);
    const fields = list.children('li').map((_, li) => {
      const item = original(li);
      return item.text().slice(item.children('strong').first().text().length).trim();
    }).get();
    const table = $(el);
    assert.equal(table.find('thead .project-title').text(), list.prev().text());
    assert.deepEqual(table.find('.fields th').map((_, th) => $(th).text()).get(),
      ['期間', '業務内容', '担当フェーズ', '開発環境', 'メンバー／役割']);
    table.find('td:nth-child(3) br, td:nth-child(4) br').replaceWith('、');
    assert.deepEqual(table.find('.overview td').map((_, td) => $(td).text().trim()).get(),
      [fields[0], list.next().text(), fields[2], fields[3], fields[1]]);
  });
  assert.ok($('p.lead-in').toArray().some(el => $(el).text() === '担当業務'));
});

test('each project contains its full description, headings, lists, and images', () => {
  const $ = load(renderResume(source, config).body);
  const original = load(new MarkdownIt({ html: true }).render(source));
  original('hr').remove();
  original('p').filter((_, p) => original(p).text().startsWith('最終更新日：')).remove();
  const lists = original('ul').filter((_, el) => original(el).find('strong').first().text() === '期間');
  $('table.project').each((i, el) => {
    const list = lists.eq(i);
    const boundary = list.prev().is('h3') ? 'h2,h3' : 'h2,h3,h4';
    const details = $(el).find('.details > td[colspan="5"]');
    const compact = s => s.replace(/\s+/g, '');
    assert.equal(compact(details.text()), compact(list.next().nextUntil(boundary).text()));
    assert.ok(!$(el).next().length || $(el).next().is('table.project,h3'));
  });
  assert.equal($('.details .image-row img').length, 2);
  assert.equal($('.details a').length, 4);
});

test('partial metadata remains intact and inline links survive project formatting', () => {
  const extra = '### 案件A\n\n- **期間** 未定\n\n説明文\n\n' +
    '### 案件B\n\n- **期間** 通年\n- **役割** 開発\n- **担当範囲** 実装\n- **開発環境** [参照](https://example.org/)\n\n概要文\n\n詳細文';
  const $ = load(renderResume(source + '\n' + extra, config).body);
  assert.equal($('h3').eq(-2).next('ul').text().trim(), '期間 未定');
  const table = $('table.project').last();
  assert.equal(table.find('a').attr('href'), 'https://example.org/');
  assert.equal(table.find('.details p').text(), '詳細文');
});

test('Markdown image blocks preserve image data and remain grouped', () => {
  const changed = source.replace(/<img src="([^\"]+)" alt="([^\"]+)" width="400">/g, '![$2]($1)');
  const $ = load(renderResume(changed, config).body);
  assert.equal($('.image-row').length, 1);
  assert.equal($('.image-row img').length, 2);
  assert.equal($('.image-row .image-row').length, 0);
});
