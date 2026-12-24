<?php
/** First activation: create the pages, menus and settings from content/site.json. Runs once, never replaces your pages. */
defined( 'ABSPATH' ) || exit;

// Not on after_switch_theme: every request that arrives while that hook runs would start it again. By 100 WordPress has
// finished its own switch (99), which resets the menu locations.
add_action( 'init', 'artiseon_import', 100 );

function artiseon_import() {
	if ( get_option( 'artiseon_imported' ) || wp_installing() || is_customize_preview() ) {
		return;
	}
	// One request at a time. If it dies half way, another one carries on after 5 minutes.
	require_once ABSPATH . 'wp-admin/includes/class-wp-upgrader.php';
	if ( ! WP_Upgrader::create_lock( 'artiseon_import', 5 * MINUTE_IN_SECONDS ) ) {
		return;
	}
	wp_cache_delete( 'alloptions', 'options' ); // This request may have read its settings before another one finished the import.
	wp_cache_delete( 'notoptions', 'options' );
	if ( ! get_option( 'artiseon_imported' ) ) {
		ignore_user_abort( true );
		if ( function_exists( 'set_time_limit' ) ) { // Some hosts switch it off.
			set_time_limit( 300 );
		}
		artiseon_import_site();
	}
	WP_Upgrader::release_lock( 'artiseon_import' );
}

function artiseon_import_site() {
	$site = json_decode( file_get_contents( get_template_directory() . '/content/site.json' ), true );
	if ( ! $site ) {
		return;
	}
	require_once ABSPATH . 'wp-admin/includes/file.php';
	require_once ABSPATH . 'wp-admin/includes/misc.php';
	kses_remove_filters(); // Our own markup has forms and inline SVG, which the post filter would strip.

	// Pages. Parents come before children in the file.
	$ids = array();
	foreach ( $site['pages'] as $p ) {
		$path  = trim( $p['path'], '/' );
		$old   = get_page_by_path( $path ?: 'home' );
		$draft = $old && 'draft' === $old->post_status && (int) get_option( 'wp_page_for_privacy_policy' ) === $old->ID; // WordPress's own sample policy.
		if ( $old && ! $draft ) {
			$ids[ $p['path'] ] = $old->ID;
			continue;
		}
		$parent = strpos( $path, '/' ) ? '/' . dirname( $path ) . '/' : '';
		$ids[ $p['path'] ] = wp_insert_post( wp_slash( array(
			'ID'           => $draft ? $old->ID : 0,
			'post_type'    => 'page',
			'post_status'  => 'publish',
			'post_title'   => $p['name'],
			'post_name'    => $path ? basename( $path ) : 'home',
			'post_parent'  => $ids[ $parent ] ?? 0,
			'post_content' => $p['content'],
			'comment_status' => 'closed',
			'ping_status'  => 'closed',
			'meta_input'   => array(
				'_artiseon_title'  => $p['title'],
				'_artiseon_desc'   => $p['desc'],
				'_artiseon_schema' => $p['schema'],
			),
		) ) );
	}
	kses_init();

	// Menus.
	$locations = get_theme_mod( 'nav_menu_locations', array() );
	foreach ( $site['menus'] as $location => $items ) {
		$name = 'Artiseon ' . $location;
		$menu = wp_get_nav_menu_object( $name );
		if ( ! $menu ) {
			$menu = wp_get_nav_menu_object( wp_create_nav_menu( $name ) );
			artiseon_import_menu( $menu->term_id, $items );
		}
		$locations[ $location ] = $menu->term_id;
	}
	set_theme_mod( 'nav_menu_locations', $locations );

	// Site settings.
	update_option( 'blogname', 'Artiseon' );
	update_option( 'blogdescription', 'International SEO, AEO and GEO programmes' );
	update_option( 'show_on_front', 'page' );
	update_option( 'page_on_front', $ids['/'] );
	update_option( 'default_comment_status', 'closed' );
	foreach ( array( array( 'hello-world', 'post' ), array( 'sample-page', 'page' ) ) as list( $slug, $type ) ) {
		$demo = get_page_by_path( $slug, OBJECT, $type );
		if ( $demo && $demo->post_date === $demo->post_modified ) {
			wp_trash_post( $demo->ID ); // WordPress's untouched samples. They stay in the Bin.
		}
	}
	global $wp_rewrite;
	$wp_rewrite->set_permalink_structure( '/insights/%postname%/' );
	flush_rewrite_rules();
	update_option( 'artiseon_imported', time() );
}

function artiseon_import_menu( $menu_id, $items, $parent = 0 ) {
	foreach ( $items as $i ) {
		$id = wp_update_nav_menu_item( $menu_id, 0, array(
			'menu-item-title'     => wp_slash( $i['label'] ),
			'menu-item-url'       => $i['url'],
			'menu-item-description' => wp_slash( $i['desc'] ?? '' ),
			'menu-item-type'      => 'custom',
			'menu-item-status'    => 'publish',
			'menu-item-parent-id' => $parent,
		) );
		artiseon_import_menu( $menu_id, $i['items'] ?? array(), $id );
	}
}
