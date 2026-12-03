<?php
// Local development only: php -S 127.0.0.1:8000 -t public router.php
$path=parse_url($_SERVER['REQUEST_URI'],PHP_URL_PATH);
if($path==='/'||$path==='/index.html'){require __DIR__.'/public/index.php';return true;}
if($path==='/admin'||$path==='/admin/'){require __DIR__.'/public/admin/index.php';return true;}
// Refuse paths outside the public directory and unknown resources.
$resolved=realpath(__DIR__.'/public'.rawurldecode($path));
if(!$resolved||!str_starts_with($resolved,__DIR__.'/public/')||!is_file($resolved)){http_response_code(404);echo 'Not found';return true;}
return false;
