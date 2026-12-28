<?php

declare(strict_types=1);

namespace Bench\Assignability\ReferenceAliasReturn;

function throughAlias(): int
{
    $value = 1;
    $alias = &$value;
    $alias = null;

    return $value;
}

function throughOriginal(): int
{
    $value = 1;
    $alias = &$value;
    $value = null;

    return $alias;
}
