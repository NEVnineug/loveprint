<?php
/**
 * LovePrint — lead form handler.
 * Sends the request (with optional attached layout file) to the sales email and,
 * if configured, to a Telegram chat via bot. Returns JSON {ok:true|false}.
 * Configure the constants below on the hosting.
 */
const MAIL_TO      = 'loveprint29@gmail.com';
const MAIL_FROM    = 'no-reply@loveprint.com.ua';
const TG_BOT_TOKEN = '';   // optional: Telegram bot token
const TG_CHAT_ID   = '';   // optional: chat id where leads arrive
const MAX_FILE     = 256 * 1024 * 1024;

header('Content-Type: application/json; charset=utf-8');
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); echo json_encode(['ok' => false]); exit; }
if (!empty($_POST['website'])) { echo json_encode(['ok' => true]); exit; }  // honeypot

$f = function ($k, $max = 2000) { return trim(mb_substr(strip_tags($_POST[$k] ?? ''), 0, $max)); };
$phone = $f('phone', 40);
if (strlen(preg_replace('/\D/', '', $phone)) < 10) { http_response_code(422); echo json_encode(['ok' => false, 'error' => 'phone']); exit; }

$lines = [
  'Нова заявка з сайту LovePrint',
  'Виріб: '    . $f('product', 200),
  'Ім’я: '     . $f('name', 120),
  'Телефон: '  . $phone,
  'Зв’язок: '  . $f('contact', 30),
  'Email: '    . $f('email', 120),
  'Замовлення: ' . $f('message', 4000),
  'Сторінка: ' . $f('page', 500),
];
$text = implode("\n", array_filter($lines, function ($l) { return !preg_match('/: $/u', $l); }));

$boundary = md5(uniqid('', true));
$headers  = "From: LovePrint <" . MAIL_FROM . ">\r\nMIME-Version: 1.0\r\n";
$file = $_FILES['file'] ?? null;
if ($file && $file['error'] === UPLOAD_ERR_OK && $file['size'] <= MAX_FILE) {
  $headers .= "Content-Type: multipart/mixed; boundary=\"$boundary\"\r\n";
  $body  = "--$boundary\r\nContent-Type: text/plain; charset=utf-8\r\n\r\n$text\r\n";
  $body .= "--$boundary\r\nContent-Type: application/octet-stream; name=\"" . basename($file['name']) . "\"\r\n";
  $body .= "Content-Transfer-Encoding: base64\r\nContent-Disposition: attachment; filename=\"" . basename($file['name']) . "\"\r\n\r\n";
  $body .= chunk_split(base64_encode(file_get_contents($file['tmp_name']))) . "--$boundary--";
} else {
  $headers .= "Content-Type: text/plain; charset=utf-8\r\n";
  $body = $text;
}
$sent = @mail(MAIL_TO, '=?UTF-8?B?' . base64_encode('Заявка з сайту: ' . ($f('product', 80) ?: 'прорахунок')) . '?=', $body, $headers);

if (TG_BOT_TOKEN && TG_CHAT_ID) {
  $ctx = stream_context_create(['http' => ['method' => 'POST', 'header' => 'Content-Type: application/x-www-form-urlencoded',
    'content' => http_build_query(['chat_id' => TG_CHAT_ID, 'text' => $text]), 'timeout' => 8]]);
  $tg = @file_get_contents('https://api.telegram.org/bot' . TG_BOT_TOKEN . '/sendMessage', false, $ctx);
  $sent = $sent || (bool)$tg;
}
echo json_encode(['ok' => (bool)$sent]);
