<?php
/** Post lists: blog, categories, tags, dates and search results. */
get_header();
artiseon_banner( is_search() ? 'Search: ' . get_search_query( false ) : ( is_archive() ? get_the_archive_title() : 'Insights' ) );
?>
<section class="wpr-blog-area mb--16"><div class="container"><div class="section-inner border-1 bg-white">
<?php
echo have_posts() ? '<div class="tf-grid-layout md-col-2 xl-col-3">' . artiseon_render( artiseon_post_cards( $GLOBALS['wp_query'] ) ) . '</div>' : '<p class="desc">Nothing here yet.</p>';
the_posts_pagination();
?>
</div></div></section>
<?php
get_footer();
