<?php
declare(strict_types=1);

/**
 * Optional PHP entry point. Python remains the sole scanner implementation.
 * This wrapper forwards arguments as an argument array, without a shell.
 */
$root = dirname(__DIR__, 2);
$script = $root . DIRECTORY_SEPARATOR . 'umber_finch_check.py';
if (!is_file($script)) {
    fwrite(STDERR, "Scanner source not found: " . $script . PHP_EOL);
    exit(2);
}
$configuredPython = getenv('PYTHON');
$candidates = [];
if (is_string($configuredPython) && $configuredPython !== '') {
    $candidates[] = [$configuredPython];
}
if (PHP_OS_FAMILY === 'Windows') {
    $candidates[] = ['py', '-3'];
    $candidates[] = ['python'];
} else {
    $candidates[] = ['python3'];
    $candidates[] = ['python'];
}
foreach ($candidates as $candidate) {
    $command = array_merge($candidate, [$script], array_slice($argv, 1));
    $process = @proc_open($command, [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $root);
    if (!is_resource($process)) {
        continue;
    }
    $status = proc_close($process);
    exit($status >= 0 ? $status : 1);
}
fwrite(STDERR, "Python 3.9 or newer was not found. Set the PYTHON environment variable." . PHP_EOL);
exit(127);
