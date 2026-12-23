<?php
get_header();
echo artiseon_render( file_get_contents( __DIR__ . '/content/404.html' ) );
get_footer();
