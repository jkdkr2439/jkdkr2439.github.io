const text = value => typeof value === 'string' && value.trim().length > 0;
const localized = value => text(value?.vi) && text(value?.en);
const cover = value => text(value) && /^D_Data\/media\/assets\/images\/books\/[a-z0-9-]+\.webp$/.test(value) && !value.includes('..');
const detail = value => text(value) && /^D_Data\/platform\/books\/details\/[a-z0-9-]+\.json$/.test(value) && !value.includes('..');
const route = value => text(value) && /^\/books\/[a-z0-9-]+\/$/.test(value) && !value.includes('..');

export function validateBooks(source) {
  if (source?.version !== 2 || !localized(source?.heading) || !localized(source?.label) || !Array.isArray(source?.books)) {
    return {ok: false, code: 'INVALID_BOOK_CATALOG'};
  }
  const ids = new Set();
  const routes = new Set();
  for (const book of source.books) {
    if (!text(book?.id) || ids.has(book.id) || routes.has(book.detail_route) || !localized(book.title) || !localized(book.summary) ||
        !localized(book.price_label) || !Number.isInteger(book.price) || book.price <= 0 ||
        !Number.isInteger(book.page_count) || book.page_count <= 0 || !Number.isInteger(book.entry_count) || book.entry_count <= 0 ||
        !cover(book.cover) || !detail(book.detail) || !route(book.detail_route)) {
      return {ok: false, code: 'INVALID_BOOK_ENTRY'};
    }
    ids.add(book.id);
    routes.add(book.detail_route);
  }
  if (source.books.length !== 8) return {ok: false, code: 'INVALID_BOOK_COUNT'};
  return {ok: true, value: structuredClone(source)};
}
