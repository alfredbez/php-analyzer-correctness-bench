<?php

declare(strict_types=1);

namespace Bench\Assignability\ReferenceAliasReturn;

require dirname(__DIR__) . '/src/repro.php';

foreach (['throughAlias', 'throughOriginal'] as $name) {
    $function = __NAMESPACE__ . '\\' . $name;
    try {
        $function();
        exit(1);
    } catch (\TypeError $error) {
        if (!str_contains($error->getMessage(), $function . '(): Return value must be of type int, null returned')) {
            throw $error;
        }
        echo $error->getMessage(), PHP_EOL;
    }
}
