<?php
/** Per-page search title, description, social tags and structured data, edited in the "Search appearance" box. */
defined( 'ABSPATH' ) || exit;

/** Yoast, Rank Math, AIOSEO or SEOPress is active: let the plugin own these tags, so nothing is printed twice. */
function artiseon_seo_plugin() {
	return defined( 'WPSEO_VERSION' ) || defined( 'RANK_MATH_VERSION' ) || defined( 'AIOSEO_VERSION' ) || defined( 'SEOPRESS_VERSION' );
}

add_filter( 'pre_get_document_title', function ( $title ) {
	$own = is_singular() && ! artiseon_seo_plugin() ? get_post_meta( get_queried_object_id(), '_artiseon_title', true ) : '';
	return $own ? esc_html( $own ) : $title;
} );
add_filter( 'document_title_separator', function () {
	return '|';
} );

add_action( 'wp_head', function () {
	$img = get_template_directory_uri() . '/assets/images/artiseon/';
	if ( ! has_site_icon() ) {
		echo '<link rel="icon" type="image/png" href="' . esc_url( $img . 'favicon.png' ) . '">' . "\n" . '<link rel="apple-touch-icon" href="' . esc_url( $img . 'mascot.png' ) . '">' . "\n";
	}
	if ( artiseon_seo_plugin() || ! is_singular() ) {
		return;
	}
	$id   = get_queried_object_id();
	$desc = get_post_meta( $id, '_artiseon_desc', true ) ?: ( has_excerpt( $id ) ? get_the_excerpt( $id ) : '' );
	$tags = array(
		'og:type'        => is_single() ? 'article' : 'website',
		'og:site_name'   => get_bloginfo( 'name' ),
		'og:title'       => html_entity_decode( wp_get_document_title(), ENT_QUOTES, 'UTF-8' ),
		'og:description' => $desc,
		'og:url'         => wp_get_canonical_url( $id ),
		'og:image'       => get_the_post_thumbnail_url( $id, 'full' ) ?: $img . 'gen/og-image.webp',
	);
	if ( $desc ) {
		echo '<meta name="description" content="' . esc_attr( $desc ) . '">' . "\n";
	}
	foreach ( array_filter( $tags ) as $p => $v ) {
		echo '<meta property="' . $p . '" content="' . esc_attr( $v ) . '">' . "\n";
	}
	echo '<meta name="twitter:card" content="summary_large_image">' . "\n";
	foreach ( json_decode( get_post_meta( $id, '_artiseon_schema', true ) ?: '[]' ) ?: array() as $s ) {
		$json = wp_json_encode( $s, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_HEX_TAG );
		echo '<script type="application/ld+json">' . str_replace( 'https://[DOMAIN]', untrailingslashit( home_url() ), $json ) . "</script>\n";
	}
}, 5 );

// Author archives add nothing to search and expose usernames.
add_filter( 'wp_sitemaps_add_provider', function ( $provider, $name ) {
	return 'users' === $name ? false : $provider;
}, 10, 2 );

// ---------------- Editor box ----------------
add_action( 'add_meta_boxes', function () {
	add_meta_box( 'artiseon-seo', 'Search appearance', function ( $post ) {
		wp_nonce_field( 'artiseon_seo', 'artiseon_seo_nonce' );
		$get = function ( $k ) use ( $post ) {
			return get_post_meta( $post->ID, "_artiseon_$k", true );
		};
		echo '<p><label><strong>Search title</strong><br><input type="text" class="widefat" name="artiseon_title" value="' . esc_attr( $get( 'title' ) ) . '"></label></p>'
			. '<p><label><strong>Search description</strong><br><textarea class="widefat" rows="2" name="artiseon_desc">' . esc_textarea( $get( 'desc' ) ) . '</textarea></label></p>';
		if ( current_user_can( 'unfiltered_html' ) ) {
			echo '<p><label><strong>Structured data</strong> (JSON list). If you change the FAQs on this page, change them here too.<br><textarea class="widefat code" rows="6" name="artiseon_schema">' . esc_textarea( $get( 'schema' ) ) . '</textarea></label></p>';
		}
	}, array( 'page', 'post' ), 'normal' );
} );

add_action( 'save_post', function ( $id ) {
	if ( ! isset( $_POST['artiseon_seo_nonce'] ) || ! wp_verify_nonce( sanitize_key( $_POST['artiseon_seo_nonce'] ), 'artiseon_seo' )
		|| wp_is_post_revision( $id ) || wp_is_post_autosave( $id ) || ! current_user_can( 'edit_post', $id ) ) {
		return;
	}
	update_post_meta( $id, '_artiseon_title', sanitize_text_field( $_POST['artiseon_title'] ?? '' ) );
	update_post_meta( $id, '_artiseon_desc', sanitize_textarea_field( $_POST['artiseon_desc'] ?? '' ) );
	if ( isset( $_POST['artiseon_schema'] ) && current_user_can( 'unfiltered_html' ) ) {
		$raw = trim( $_POST['artiseon_schema'] ); // Still slashed, as update_post_meta expects.
		// Broken JSON would silently drop the structured data, so the last good version is kept instead.
		if ( '' === $raw || is_array( json_decode( wp_unslash( $raw ) ) ) ) {
			update_post_meta( $id, '_artiseon_schema', $raw );
		}
	}
} );
