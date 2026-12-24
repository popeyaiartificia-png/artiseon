<?php
/** Artiseon theme: same markup, styles and scripts as the static site, content managed in WordPress. */
defined( 'ABSPATH' ) || exit;

require __DIR__ . '/inc/nav.php';
require __DIR__ . '/inc/seo.php';
require __DIR__ . '/inc/enquiries.php';
require __DIR__ . '/inc/import.php';

add_action( 'after_setup_theme', function () {
	add_theme_support( 'title-tag' );
	add_theme_support( 'post-thumbnails' );
	add_theme_support( 'automatic-feed-links' );
	add_theme_support( 'responsive-embeds' );
	add_theme_support( 'html5', array( 'search-form', 'gallery', 'caption', 'style', 'script' ) );
	add_theme_support( 'editor-styles' ); // The editor previews each section with the site's own look.
	add_editor_style( array( 'assets/css/vendor/bootstrap.min.css', 'assets/css/style.css', 'assets/css/artiseon.css', 'editor.css' ) );
	register_nav_menus( array(
		'primary' => 'Main menu (item > column title > links)',
		'footer'  => 'Footer columns (column title > links)',
		'legal'   => 'Footer legal links',
	) );
} );

// ---------------- Settings: Appearance > Customize > Artiseon details ----------------
const ARTISEON_SETTINGS = array(
	'email'     => array( 'Contact email shown on the site', '[EMAIL]', 'sanitize_text_field' ),
	'phone'     => array( 'Phone number shown on the site', '+91 91044 88859', 'sanitize_text_field' ),
	'booking'   => array( 'Booking calendar link (Book a Strategy Meeting page)', '[BOOKING URL]', 'esc_url_raw' ),
	'recipient' => array( 'Send form enquiries to (empty = site admin email)', '', 'sanitize_email' ),
);

add_action( 'customize_register', function ( $c ) {
	$c->add_section( 'artiseon', array( 'title' => 'Artiseon details', 'priority' => 20 ) );
	foreach ( ARTISEON_SETTINGS as $key => list( $label, , $sanitize ) ) {
		$c->add_setting( "artiseon_$key", array( 'sanitize_callback' => $sanitize ) );
		$c->add_control( "artiseon_$key", array( 'label' => $label, 'section' => 'artiseon' ) );
	}
} );

/** A setting's value. Until it is filled in, the page keeps showing its [PLACEHOLDER], as the static site did. */
function artiseon_setting( $key ) {
	return get_theme_mod( "artiseon_$key" ) ?: ARTISEON_SETTINGS[ $key ][1];
}

// ---------------- Rendering ----------------
/** Turn the site's portable markup (/assets/..., /about/, [EMAIL]...) into this install's real URLs and details. */
function artiseon_render( $html ) {
	static $map;
	if ( ! $map ) {
		$home  = wp_make_link_relative( home_url( '/' ) );
		$phone = artiseon_setting( 'phone' );
		$map   = array(
			'"/assets/'         => '"' . wp_make_link_relative( get_template_directory_uri() ) . '/assets/',
			'href="/assets/'    => 'href="' . wp_make_link_relative( get_template_directory_uri() ) . '/assets/', // Longer than the next rule, so it wins.
			'href="/'           => 'href="' . $home,
			'href="//'          => 'href="//',
			'tel:[PHONE]'       => 'tel:' . preg_replace( '/[^\d+]/', '', $phone ),
			'[PHONE]'           => esc_html( $phone ),
			'[EMAIL]'           => esc_html( artiseon_setting( 'email' ) ),
			'[BOOKING URL]'     => esc_attr( artiseon_setting( 'booking' ) ),
			'[FORM ENDPOINT]'   => esc_url( rest_url( 'artiseon/v1/enquiry' ) ),
			// Honeypot: people never see it, bots fill it in.
			'</form>'           => '<input type="text" name="art_hp" value="" tabindex="-1" autocomplete="off" aria-hidden="true" style="display:none"></form>',
		);
	}
	return strtr( $html, $map );
}

/** /assets/... was the static site's image path. Old links and the editor preview still find the file in the theme. */
add_action( 'template_redirect', function () {
	$path = is_404() ? (string) wp_parse_url( $_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH ) : '';
	if ( preg_match( '#^' . preg_quote( wp_make_link_relative( home_url( '/' ) ), '#' ) . '(assets/[\w/ .-]+)$#', $path, $m )
		&& false === strpos( $m[1], '..' ) && is_file( get_template_directory() . '/' . $m[1] ) ) {
		wp_safe_redirect( get_template_directory_uri() . '/' . $m[1], 301 );
		exit;
	}
}, 1 );

/** Hand-built pages hold only Custom HTML and shortcode blocks. They must be printed untouched. */
function artiseon_is_handmade( $post = null ) {
	$post = get_post( $post );
	return $post && 'page' === $post->post_type && has_block( 'html', $post )
		&& ! preg_match( '/<!-- wp:(?!html[ \/]|shortcode[ \/])/', $post->post_content );
}

add_action( 'template_redirect', function () {
	if ( ! is_singular() || artiseon_is_handmade() ) {
		remove_action( 'wp_enqueue_scripts', 'wp_enqueue_global_styles' );
		remove_action( 'wp_footer', 'wp_enqueue_global_styles', 1 );
	}
	if ( is_page() && artiseon_is_handmade() ) {
		remove_filter( 'the_content', 'wptexturize' );
		remove_filter( 'the_content', 'convert_smilies', 20 );
		remove_filter( 'the_content', 'wp_filter_content_tags', 12 );
	}
} );
add_filter( 'the_content', 'artiseon_render', 99 );

// ---------------- Assets: same files, same order, same defer as the static site ----------------
const ARTISEON_CSS = array( 'plugins/swiper.min', 'plugins/metismenu', 'vendor/bootstrap.min', 'vendor/animate', 'plugins/odometer', 'style', 'artiseon' );
const ARTISEON_JS  = array( 'plugins/jquery.min', 'plugins/bootstrap.min', 'plugins/metismenu', 'vendor/jqueryui', 'vendor/waypoint', 'plugins/swiper', 'plugins/gsap.min', 'plugins/scrolltigger', 'plugins/smoothscroll', 'vendor/split-text', 'vendor/split-type', 'vendor/wow', 'vendor/text-plugin', 'plugins/odometer', 'main', 'artiseon' );

add_action( 'wp_enqueue_scripts', function () {
	$url = get_template_directory_uri() . '/assets';
	$dir = get_template_directory() . '/assets';
	foreach ( ARTISEON_CSS as $f ) {
		wp_enqueue_style( 'artiseon-' . basename( $f ), "$url/css/$f.css", array(), filemtime( "$dir/css/$f.css" ) );
	}
	foreach ( ARTISEON_JS as $f ) {
		wp_enqueue_script( 'artiseon-' . basename( $f ), "$url/js/$f.js", array(), filemtime( "$dir/js/$f.js" ), array( 'in_footer' => true, 'strategy' => 'defer' ) );
	}
	// Posts and pages made with the normal editor need this and the block styles. The hand-built pages need neither.
	if ( is_singular() && ! artiseon_is_handmade() ) {
		wp_enqueue_style( 'artiseon-theme', get_stylesheet_uri(), array(), filemtime( get_template_directory() . '/style.css' ) );
	} else {
		foreach ( array( 'wp-block-library', 'classic-theme-styles' ) as $h ) {
			wp_dequeue_style( $h );
		}
	}
}, 100 );

// The two text fonts start loading with the page, before the stylesheet that names them is read.
add_action( 'wp_head', function () {
	foreach ( array( 'urbanist', 'space-grotesk' ) as $f ) {
		echo '<link rel="preload" href="' . esc_url( get_template_directory_uri() . "/assets/fonts/$f.woff2" ) . '" as="font" type="font/woff2" crossorigin>' . "\n";
	}
}, 1 );

// Things WordPress adds to every page that this site does not use.
remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
remove_action( 'wp_print_styles', 'print_emoji_styles' );
remove_action( 'wp_enqueue_scripts', 'wp_enqueue_emoji_styles' );
remove_action( 'wp_head', 'wp_generator' );
remove_action( 'wp_head', 'rsd_link' );
remove_action( 'wp_head', 'wp_shortlink_wp_head' );
add_filter( 'wp_img_tag_add_auto_sizes', '__return_false' );

// ---------------- Blog ----------------
/** Cards for published posts, in the site's own article card design. */
function artiseon_post_cards( $query ) {
	$out = '';
	while ( $query->have_posts() ) {
		$query->the_post();
		$cat  = get_the_category();
		$img  = get_the_post_thumbnail( null, 'large' ) ?: '<img src="/assets/images/artiseon/gen/blog-seo.webp" alt="" loading="lazy">';
		$out .= '<div class="article-blog no-div"><div class="blog-image img-style">' . $img . '</div><div class="blog-content"><div class="infor"><p class="infor_sub text-secondary">'
			. esc_html( $cat ? $cat[0]->name : 'Insights' ) . '</p><h3 class="h6 fw-semibold"><a href="' . esc_url( get_permalink() ) . '">' . esc_html( get_the_title() ) . '</a></h3></div></div></div>';
	}
	wp_reset_postdata();
	return $out;
}

/** [artiseon_posts]: used on the Insights page. Prints nothing until the first post is published. */
add_shortcode( 'artiseon_posts', function () {
	$cards = artiseon_post_cards( new WP_Query( array( 'posts_per_page' => 30, 'no_found_rows' => true ) ) );
	return $cards ? '<section class="wpr-blog-area mb--16" id="latest"><div class="container"><div class="section-inner border-1 bg-white"><div class="section-title-area"><p class="sub-title">INSIGHTS</p><h2 class="section-title second-font font-semi-bold text-normal">Latest articles</h2></div><div class="tf-grid-layout md-col-2 xl-col-3">' . $cards . '</div></div></div></section>' : '';
} );

/** The inner-page banner, for posts, archives and pages written in the normal editor. */
function artiseon_banner( $title, $desc = '', $crumbs = array() ) {
	$trail = '<a href="/">Home</a> <span>/</span> ';
	foreach ( $crumbs as $name => $href ) {
		$trail .= '<a href="' . esc_url( $href ) . '">' . esc_html( $name ) . '</a> <span>/</span> ';
	}
	$title = esc_html( wp_strip_all_tags( $title ) );
	echo artiseon_render( '<section class="wpr-banner-area breadcrumb"><div class="container"><div class="banner-content-area"><nav class="crumbs" aria-label="Breadcrumb">' . $trail . '<span aria-current="page">' . $title . '</span></nav>
  <h1 class="section-title text-normal wow scaleIn" data-wow-delay=".3s">' . $title . '</h1>' . ( $desc ? '<p class="desc">' . esc_html( $desc ) . '</p>' : '' ) . '
  <div class="bg-shape"><img src="/assets/images/banner/shape/bg-shape.svg" alt=""></div>
  <div class="banner-shape-area"><img src="/assets/images/banner/shape/shape-01.svg" width="200" alt="" class="one wow fadeInLeft" data-wow-delay=".3s"><img src="/assets/images/banner/shape/shape-02.svg" width="220" alt="" class="two wow fadeInLeft" data-wow-delay=".3s"></div>
</div></div></section>' );
}
