<?php
/**
 * Email Subscription Handler for US AI Politics
 * SIMPLE VERSION - Uses PHP mail() function
 * 
 * This version works on most cPanel servers without additional libraries.
 * If emails aren't sending, use subscribe.php with PHPMailer instead.
 */

// ============================================
// CONFIGURATION
// ============================================
$config = [
    'to_email' => 'news@usaipolitics.com',
    'to_name'  => 'US AI Politics',
];

// ============================================
// CORS and Headers
// ============================================
header('Content-Type: application/json');
header('Access-Control-Allow-Origin: https://usaipolitics.com');
header('Access-Control-Allow-Methods: POST');
header('Access-Control-Allow-Headers: Content-Type');
header('X-Content-Type-Options: nosniff');

// Handle preflight
if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(200);
    exit();
}

// ============================================
// Validate Request
// ============================================
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(['success' => false, 'message' => 'Method not allowed']);
    exit();
}

// Get email from POST data
$input = json_decode(file_get_contents('php://input'), true);
$email = isset($input['email']) ? trim($input['email']) : '';

// Validate email
if (empty($email)) {
    http_response_code(400);
    echo json_encode(['success' => false, 'message' => 'Email is required']);
    exit();
}

if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    http_response_code(400);
    echo json_encode(['success' => false, 'message' => 'Invalid email address']);
    exit();
}

// Reject CSV-unsafe characters (double-quote = delimiter, comma = separator)
if (strlen($email) > 254 || strpbrk($email, '",') !== false) {
    http_response_code(400);
    echo json_encode(['success' => false, 'message' => 'Invalid email address']);
    exit();
}

// Honeypot: bots that fill the hidden "website" field are silently discarded
if (isset($input['website']) && $input['website'] !== '') {
    echo json_encode(['success' => true, 'message' => 'Thank you for subscribing!']);
    exit();
}

// ============================================
// Per-IP rate limit (60s cooldown)
// The throttle file is web-denied by the .htaccess *.log rule.
// ============================================
$ip = filter_var($_SERVER['REMOTE_ADDR'] ?? '', FILTER_VALIDATE_IP) ?: 'unknown';
$throttleFile = __DIR__ . '/subscribe-throttle.log';
$cooldown = 60;
$throttleLines = [];
if (is_file($throttleFile)) {
    $throttleLines = array_values(array_filter(explode("\n", (string) file_get_contents($throttleFile))));
    foreach ($throttleLines as $line) {
        $parts = explode('|', $line);
        if (count($parts) === 2 && $parts[0] === $ip && (time() - (int) $parts[1]) < $cooldown) {
            http_response_code(429);
            echo json_encode(['success' => false, 'message' => 'Too many requests. Please try again shortly.']);
            exit();
        }
    }
}
$throttleLines[] = $ip . '|' . time();
file_put_contents($throttleFile, implode("\n", array_slice($throttleLines, -200)) . "\n", LOCK_EX);

// ============================================
// Save to CSV file (primary storage)
// ============================================
$timestamp = date('Y-m-d H:i:s');

// Neutralize spreadsheet formula injection (cells starting with = + - @ or tab)
$csvSafe = static function ($v) {
    return preg_match('/^[=+\-@\t\r]/', $v) ? "'" . $v : $v;
};
$csvLine = '"' . $csvSafe($timestamp) . '","' . $csvSafe($email) . '","' . $csvSafe($ip) . '"' . "\n";

$csvFile = 'subscribers.csv';
if (!file_exists($csvFile)) {
    file_put_contents($csvFile, "\"Timestamp\",\"Email\",\"IP\"\n");
}
file_put_contents($csvFile, $csvLine, FILE_APPEND | LOCK_EX);

// ============================================
// Send Notification Email
// ============================================
$to = $config['to_email'];
$subject = 'New Newsletter Subscriber';

$message = "
<html>
<head>
    <title>New Newsletter Subscription</title>
</head>
<body style='font-family: Arial, sans-serif; color: #333;'>
    <h2 style='color: #1a1a1a;'>New Newsletter Subscription</h2>
    <p>A new subscriber has signed up for the US AI Politics newsletter:</p>
    <table style='border-collapse: collapse; margin: 20px 0;'>
        <tr>
            <td style='padding: 8px 12px; background: #f5f5f5; font-weight: bold;'>Email:</td>
            <td style='padding: 8px 12px;'><a href='mailto:$email'>$email</a></td>
        </tr>
        <tr>
            <td style='padding: 8px 12px; background: #f5f5f5; font-weight: bold;'>Date:</td>
            <td style='padding: 8px 12px;'>$timestamp</td>
        </tr>
        <tr>
            <td style='padding: 8px 12px; background: #f5f5f5; font-weight: bold;'>IP Address:</td>
            <td style='padding: 8px 12px;'>$ip</td>
        </tr>
    </table>
    <p style='color: #666; font-size: 12px;'>This subscriber has been added to subscribers.csv</p>
</body>
</html>
";

$headers = [
    'MIME-Version: 1.0',
    'Content-type: text/html; charset=UTF-8',
    'From: US AI Politics <noreply@usaipolitics.com>',
    'Reply-To: ' . $email,
    'X-Mailer: PHP/' . phpversion()
];

$mailSent = mail($to, $subject, $message, implode("\r\n", $headers));

if ($mailSent) {
    echo json_encode([
        'success' => true, 
        'message' => 'Thank you for subscribing!'
    ]);
} else {
    // Even if mail fails, we saved to CSV, so return success
    error_log("Mail failed for subscriber: $email");
    echo json_encode([
        'success' => true, 
        'message' => 'Thank you for subscribing!'
    ]);
}
