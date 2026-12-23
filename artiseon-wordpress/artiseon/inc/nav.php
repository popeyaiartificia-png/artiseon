<?php
/** Menus: Appearance > Menus drives the same mega menu, mobile menu and footer markup as the static site. */
defined( 'ABSPATH' ) || exit;

/** Menu items for a location as a tree: each item gets ->children. */
function artiseon_menu( $location ) {
	static $cache = array();
	if ( isset( $cache[ $location ] ) ) {
		return $cache[ $location ];
	}
	$ids   = get_nav_menu_locations();
	$items = empty( $ids[ $location ] ) ? array() : ( wp_get_nav_menu_items( $ids[ $location ] ) ?: array() );
	$by_id = array();
	foreach ( $items as $i ) {
		$i->children       = array();
		$by_id[ $i->ID ] = $i;
	}
	$tree = array();
	foreach ( $items as $i ) {
		if ( isset( $by_id[ $i->menu_item_parent ] ) ) {
			$by_id[ $i->menu_item_parent ]->children[] = $i;
		} else {
			$tree[] = $i;
		}
	}
	return $cache[ $location ] = $tree;
}

/** Links of a column. A second-level item with no links of its own is shown as a link itself. */
function artiseon_column_links( $col ) {
	return $col->children ?: array( $col );
}

/** True when a column's title is a link of its own, above the column's links. */
function artiseon_titled( $col ) {
	return $col->children && '#' !== $col->url;
}

function artiseon_link( $item, $class = '', $desc = '' ) {
	return '<a href="' . esc_url( $item->url ) . '"' . ( $class ? " class=\"$class\"" : '' )
		. ( $item->target ? ' target="' . esc_attr( $item->target ) . '" rel="noopener"' : '' ) . '>' . esc_html( $item->title )
		. ( $desc ? '<br><span class="item-desc">' . esc_html( $desc ) . '</span>' : '' ) . '</a>';
}

/** True when the current page is the item's page, sits below it, or is one of the pages in its dropdown. */
function artiseon_is_active( $item ) {
	$path = wp_parse_url( home_url( add_query_arg( array() ) ), PHP_URL_PATH ) ?: '/';
	$base = wp_make_link_relative( home_url( '/' ) );
	if ( '/' !== $base && 0 === strpos( $path, rtrim( $base, '/' ) . $base ) ) {
		$path = substr( $path, strlen( rtrim( $base, '/' ) ) ); // subfolder installs: REQUEST_URI already has the folder.
	}
	$links = array( $item );
	foreach ( $item->children as $col ) {
		$links = array_merge( $links, artiseon_column_links( $col ) );
	}
	foreach ( $links as $l ) {
		$url = wp_make_link_relative( $l->url );
		if ( '/' !== $base && 0 !== strpos( $url, $base ) ) {
			$url = rtrim( $base, '/' ) . $url;
		}
		if ( false === strpos( $url, '#' ) && $url !== $base && '' !== trim( $url, '/' ) && 0 === strpos( $path, trailingslashit( $url ) ) ) {
			return true;
		}
	}
	return false;
}

function artiseon_desktop_nav() {
	foreach ( artiseon_menu( 'primary' ) as $item ) {
		$cols  = $item->children;
		$class = 'menu-item' . ( artiseon_is_active( $item ) ? ' active' : '' ) . ( $cols ? ' has-dropdown' : '' );
		echo '<li class="' . $class . '"><a class="main-element wpr-dropdown-main-element" href="' . esc_url( $item->url ) . '">' . esc_html( strtoupper( $item->title ) ) . '</a>';
		if ( $cols ) {
			echo '<ul class="sub-menu mega cols-' . min( 3, count( $cols ) ) . '">';
			foreach ( $cols as $col ) {
				echo '<li class="mega-col"><p class="mega-title">' . ( artiseon_titled( $col ) ? artiseon_link( $col ) : esc_html( $col->title ) ) . '</p><ul>';
				foreach ( artiseon_column_links( $col ) as $l ) {
					echo '<li class="sub-menu-item">' . artiseon_link( $l, 'item-link link1', $l->description ) . '</li>';
				}
				echo '</ul></li>';
			}
			echo '</ul>';
		}
		echo '</li>';
	}
}

function artiseon_mobile_nav() {
	foreach ( artiseon_menu( 'primary' ) as $n => $item ) {
		$label = esc_html( strtoupper( $item->title ) );
		if ( ! $item->children ) {
			echo '<li class="menu-item"><a class="main-element" href="' . esc_url( $item->url ) . '">' . $label . '</a></li>';
			continue;
		}
		echo '<li class="menu-item"><button class="main-element collapsed w-100 text-start bg-transparent border-0" data-bs-toggle="collapse" data-bs-target="#m' . $n . '" aria-expanded="false" aria-controls="m' . $n . '">' . $label . '</button>'
			. '<ul id="m' . $n . '" class="collapse list-unstyled ps-3" data-bs-parent="#mobile-menu"><li><a href="' . esc_url( $item->url ) . '" class="sub-menu">' . esc_html( $item->title ) . ' overview</a></li>';
		foreach ( $item->children as $col ) {
			if ( artiseon_titled( $col ) ) {
				echo '<li class="m-group">' . artiseon_link( $col, 'sub-menu' ) . '</li>';
			}
			foreach ( artiseon_column_links( $col ) as $l ) {
				echo '<li>' . artiseon_link( $l, 'sub-menu' ) . '</li>';
			}
		}
		echo '</ul></li>';
	}
}

function artiseon_footer_nav() {
	foreach ( artiseon_menu( 'footer' ) as $col ) {
		echo '<div class="f-col"><p class="f-title">' . esc_html( $col->title ) . '</p><ul>';
		foreach ( artiseon_column_links( $col ) as $l ) {
			echo '<li>' . artiseon_link( $l ) . '</li>';
		}
		echo '</ul></div>';
	}
}

function artiseon_legal_nav() {
	echo implode( '', array_map( function ( $i ) {
		return '<li>' . artiseon_link( $i ) . '</li>';
	}, artiseon_menu( 'legal' ) ) );
}
