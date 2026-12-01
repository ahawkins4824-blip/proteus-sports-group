/**
 * Proteus x Halswell United Academy 2027: website expressions of interest -> Google Sheet.
 * One copy of this script goes in each Academy responses sheet:
 *   - "2027 Halswell United AFC Academy Expression of Interest Forms. (Responses)"
 *   - "2027 Non Club academy expression (Responses)"
 *
 * Website entries are added to the "Form_Responses" tab under the same columns as the Google
 * Form responses (Timestamp, Full Player Name, DOB, Primary Email address, Primary Cell Phone
 * Number, 2026 seasonal team, Preferred Position(s)). Columns are matched by their heading, so
 * keep the headings as they are; extra columns you add (Status, Notes) are left blank.
 *
 * Setup: in the spreadsheet, Extensions > Apps Script, replace the code with this file, Save,
 * then Deploy > New deployment > Web app (Execute as: Me, Who has access: Anyone) > Deploy.
 * To update an existing deployment: Deploy > Manage deployments > pencil > Version: New version
 * > Deploy (the /exec link stays the same).
 */

const TAB_NAME = 'Form_Responses';
const MAX_LENGTH = 3000;

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const data = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    if (data.botcheck) return reply({ result: 'success' }); // quietly ignore spam bots

    // Match incoming fields to sheet headings, ignoring case and punctuation.
    const fields = {};
    Object.keys(data.fields || {}).forEach(function (key) { fields[norm(key)] = data.fields[key]; });
    if (!fields[norm('Primary Email address')]) return reply({ result: 'error', message: 'Missing email' });

    const book = SpreadsheetApp.getActiveSpreadsheet();
    const sheet = book.getSheetByName(TAB_NAME) || book.getSheets()[0];
    const headers = sheet.getRange(1, 1, 1, Math.max(sheet.getLastColumn(), 1)).getValues()[0];

    sheet.appendRow(headers.map(function (header) {
      const key = norm(header);
      if (key === 'timestamp') return new Date();
      return key in fields ? clean(fields[key]) : '';
    }));
    return reply({ result: 'success' });
  } catch (err) {
    return reply({ result: 'error', message: String(err) });
  } finally {
    lock.releaseLock();
  }
}

function doGet() {
  return reply({ result: 'ok' });
}

function norm(text) {
  return String(text).toLowerCase().replace(/[^a-z0-9]/g, '');
}

// Dates (YYYY-MM-DD) become real dates; phone numbers keep their leading 0;
// values starting with = + - @ are never treated as formulas.
function clean(value) {
  const text = value === undefined || value === null ? '' : String(value).trim().slice(0, MAX_LENGTH);
  const date = text.match(/^(\d{4})-(\d{2})-(\d{2})$/);
  if (date) return new Date(Number(date[1]), Number(date[2]) - 1, Number(date[3]));
  return /^[=+\-@]/.test(text) || /^0[\d ]+$/.test(text) ? "'" + text : text;
}

function reply(body) {
  return ContentService.createTextOutput(JSON.stringify(body)).setMimeType(ContentService.MimeType.JSON);
}
