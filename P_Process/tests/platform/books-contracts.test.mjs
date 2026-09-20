import test from 'node:test';
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { validateBooks } from '../../platform/books/contracts.mjs';

test('accepts the canonical eight-book catalog with detail routes', async () => {
  const payload = JSON.parse(await readFile('D_Data/platform/books/catalog.json', 'utf8'));
  const result = validateBooks(payload);
  assert.equal(result.ok, true);
  assert.equal(result.value.books.length, 8);
  assert.deepEqual(result.value.books.map(book => book.price), [200000, 350000, 350000, 350000, 500000, 1000000, 350000, 350000]);
  assert.equal(new Set(result.value.books.map(book => book.detail_route)).size, 8);
});

test('rejects duplicate ids, remote covers, and invalid prices', () => {
  const book = id => ({id,title:{vi:id,en:id},summary:{vi:'x',en:'x'},price:1,price_label:{vi:'1',en:'1'},page_count:1,entry_count:1,cover:`D_Data/media/assets/images/books/${id}.webp`,detail:`D_Data/platform/books/details/${id}.json`,detail_route:`/books/${id}/`});
  const base = {version:2,label:{vi:'Sách',en:'Books'},heading:{vi:'Tám',en:'Eight'},books:['a','b','c','d','e','f','g','h'].map(book)};
  assert.equal(validateBooks({...base,books:[book('a'),book('a'),...base.books.slice(2)]}).ok, false);
  assert.equal(validateBooks({...base,books:[{...book('a'),cover:'https://example.com/a.webp'},...base.books.slice(1)]}).ok, false);
  assert.equal(validateBooks({...base,books:[{...book('a'),price:0},...base.books.slice(1)]}).ok, false);
  assert.equal(validateBooks({...base,books:[{...book('a'),detail_route:'/books/b/'},...base.books.slice(1)]}).ok, false);
});
