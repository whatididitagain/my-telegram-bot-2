// Apps Script для Google-таблицы "Боты — юзеры /start".
// Куда вставлять: открой таблицу → меню Extensions (Расширения) → Apps Script →
// удали пустой код, вставь этот → сохрани.
// Как развернуть: Deploy (Развернуть) → New deployment → шестерёнка → тип "Web app" →
//   Execute as: Me (от моего имени)
//   Who has access: Anyone (Все, даже без входа)
// → Deploy → скопируй "Web app URL".
// Этот URL положи в переменную окружения SHEETS_WEBHOOK_URL на хостинге КАЖДОГО бота.

function doPost(e) {
  var lock = LockService.getScriptLock();
  lock.waitLock(30000);
  try {
    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var sheet = ss.getSheetByName('Users') || ss.getSheets()[0];
    var d = JSON.parse(e.postData.contents);
    if (sheet.getLastRow() === 0) {
      sheet.appendRow(['timestamp', 'brand', 'user_id', 'username',
                       'first_name', 'last_name', 'language_code', 'is_premium']);
    }
    sheet.appendRow([
      d.timestamp || '', d.brand || '', d.user_id || '', d.username || '',
      d.first_name || '', d.last_name || '', d.language_code || '', d.is_premium || ''
    ]);
    return ContentService
      .createTextOutput(JSON.stringify({ ok: true }))
      .setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService
      .createTextOutput(JSON.stringify({ ok: false, error: String(err) }))
      .setMimeType(ContentService.MimeType.JSON);
  } finally {
    lock.releaseLock();
  }
}

// Проверка, что веб-приложение живо: просто открой Web app URL в браузере,
// должно вернуть {"ok":true,...}.
function doGet(e) {
  return ContentService
    .createTextOutput(JSON.stringify({ ok: true, service: 'start-logger' }))
    .setMimeType(ContentService.MimeType.JSON);
}
