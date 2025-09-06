<?php
header('Content-Type: application/json');
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: GET, POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type');

// Use the working Python method (simplified approach)
$command = 'python download_final_excel.py 2>&1';
$output = [];
$returnCode = 0;

exec($command, $output, $returnCode);

// Parse the output
$outputText = implode("\n", $output);

// Extract last C column cell value from Python output
$lastCValue = "Not found";
if (preg_match('/LAST_C_VALUE:\s*(.+)/', $outputText, $matches)) {
    $lastCValue = trim($matches[1]);
}

// Check if file was actually downloaded
$downloadedFile = __DIR__ . '/final-test.xlsx';
$fileExists = file_exists($downloadedFile);
$fileSize = $fileExists ? filesize($downloadedFile) : 0;

// Success if file exists and is reasonably large (more than 10KB indicates real data)
$success = $fileExists && $fileSize > 10000;

if ($success) {
    echo json_encode([
        'success' => true,
        'message' => 'File downloaded successfully as final-test.xlsx! File size: ' . $fileSize . ' bytes.',
        'file_path' => $downloadedFile,
        'file_size' => $fileSize,
        'last_c_value' => $lastCValue
    ]);
} else {
    echo json_encode([
        'success' => false,
        'message' => 'Download failed. File exists: ' . ($fileExists ? 'Yes' : 'No') . ', Size: ' . $fileSize . ' bytes. Output: ' . substr($outputText, 0, 500) . '...',
        'last_c_value' => $lastCValue
    ]);
}
?>