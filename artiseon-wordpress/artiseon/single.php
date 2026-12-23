<?php
get_header();
the_post();
artiseon_banner( get_the_title(), has_excerpt() ? get_the_excerpt() : '', array( 'Insights' => home_url( '/insights/' ) ) );
?>
<article class="art-section mb--16"><div class="container"><div class="section-inner border-1 bg-white"><div class="art-body art-post">
<p class="sub-title"><?php echo esc_html( get_the_date() . ' / ' . get_the_author() ); ?></p>
<?php
the_post_thumbnail( 'full' );
the_content();
wp_link_pages();
?>
</div></div></div></article>
<?php
get_footer();
