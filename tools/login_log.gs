/**
 * Журнал входов в портфолио NAVA.
 *
 * Как подключить (один раз, ~5 минут):
 * 1. Создайте Google-таблицу, например «NAVA Portfolio — входы».
 * 2. В таблице: Расширения → Apps Script. Удалите всё и вставьте этот код. Сохраните.
 * 3. Начать развёртывание → Новое развёртывание → тип «Веб-приложение».
 *      Запуск от имени: Я
 *      У кого есть доступ: Все
 *    Нажмите «Начать развёртывание» и разрешите доступ к таблице.
 * 4. Скопируйте адрес веб-приложения (https://script.google.com/macros/s/.../exec)
 *    и вставьте его в index.html в строку  const LOG_URL = "";
 */

const HEADER = ["Дата и время (Белград)", "Компания", "Событие", "Часовой пояс клиента",
                "Язык", "Экран", "Устройство / браузер"];

function doPost(e) {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
  if (sheet.getLastRow() === 0) {
    sheet.appendRow(HEADER);
    sheet.getRange(1, 1, 1, HEADER.length).setFontWeight("bold");
    sheet.setFrozenRows(1);
  }

  let d = {};
  try { d = JSON.parse(e.postData.contents); } catch (err) {}
  const clean = v => String(v || "").slice(0, 300).replace(/^[=+\-@]/, "'$&");

  const when = Utilities.formatDate(new Date(), "Europe/Belgrade", "dd.MM.yyyy HH:mm:ss");
  sheet.appendRow([when, clean(d.company), clean(d.event), clean(d.timezone),
                   clean(d.language), clean(d.screen), clean(d.device)]);

  return ContentService.createTextOutput("ok");
}
