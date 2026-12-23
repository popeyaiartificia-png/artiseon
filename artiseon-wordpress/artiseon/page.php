<?php
get_header();
the_post();
$handmade = false !== strpos( $post->post_content, '<section' );
if ( $handmade ) {
	the_content();
} else {
	artiseon_banner( get_the_title() );
	echo '<section class="art-section mb--16"><div class="container"><div class="section-inner border-1 bg-white"><div class="art-body art-post">';
	the_content();
	echo '</div></div></div></section>';
}
get_footer();
