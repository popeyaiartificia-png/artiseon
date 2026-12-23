<?php
/** The site's forms: every enquiry is saved under Enquiries in wp-admin, then emailed. */
defined( 'ABSPATH' ) || exit;

add_action( 'init', function () {
	$admin = array_fill_keys( array( 'edit_post', 'read_post', 'delete_post', 'edit_posts', 'edit_others_posts', 'publish_posts', 'read_private_posts', 'delete_posts' ), 'manage_options' );
	register_post_type( 'artiseon_enquiry', array(
		'labels'       => array( 'name' => 'Enquiries', 'singular_name' => 'Enquiry', 'edit_item' => 'Enquiry', 'all_items' => 'All enquiries', 'search_items' => 'Search enquiries', 'not_found' => 'No enquiries yet.' ),
		'public'       => false,
		'show_ui'      => true,
		'menu_icon'    => 'dashicons-email-alt',
		'menu_position' => 25,
		'supports'     => array( 'title', 'editor' ),
		'map_meta_cap' => false,
		'capabilities' => $admin + array( 'create_posts' => 'do_not_allow' ), // Enquiries are personal data: administrators only.
	) );
} );

// The list shows every submitted detail, so a lead can be read without opening it.
add_filter( 'manage_artiseon_enquiry_posts_columns', function ( $cols ) {
	return array( 'cb' => $cols['cb'], 'title' => 'Lead', 'details' => 'Details', 'date' => $cols['date'] );
} );
add_action( 'manage_artiseon_enquiry_posts_custom_column', function ( $col, $id ) {
	if ( 'details' === $col ) {
		echo nl2br( esc_html( wp_strip_all_tags( get_post( $id )->post_content ) ) );
	}
}, 10, 2 );

add_action( 'rest_api_init', function () {
	register_rest_route( 'artiseon/v1', '/enquiry', array(
		'methods'             => 'POST',
		'permission_callback' => '__return_true', // Public form. No nonce: it would expire inside cached pages.
		'callback'            => 'artiseon_save_enquiry',
	) );
} );

// ---------------- Half-price offer: proof of spend ----------------
/** Proofs are invoices: random names, no direct web access, and only administrators can download them. */
function artiseon_proof_dir() {
	return wp_upload_dir()['basedir'] . '/artiseon-proof';
}

/** Check and store the uploaded proof. Returns its stored name, or an error the visitor can act on. */
function artiseon_save_proof( $file ) {
	$error = $file['error'] ?? UPLOAD_ERR_NO_FILE;
	if ( UPLOAD_ERR_INI_SIZE === $error || ( $file['size'] ?? 0 ) > 5 * MB_IN_BYTES ) {
		return new WP_Error( 'proof_size', 'That file is too large. Please attach a smaller one.', array( 'status' => 400 ) );
	}
	if ( UPLOAD_ERR_OK !== $error || ! is_string( $file['name'] ) ) {
		return new WP_Error( 'proof_missing', 'Please attach proof of your current spend.', array( 'status' => 400 ) );
	}
	require_once ABSPATH . 'wp-admin/includes/file.php';
	$type = wp_check_filetype_and_ext( $file['tmp_name'], $file['name'], array( 'pdf' => 'application/pdf', 'jpg|jpeg' => 'image/jpeg', 'png' => 'image/png', 'webp' => 'image/webp' ) );
	if ( ! $type['ext'] ) {
		return new WP_Error( 'proof_type', 'Proof must be a PDF, JPG, PNG or WebP file.', array( 'status' => 400 ) );
	}
	$dir  = artiseon_proof_dir();
	$name = bin2hex( random_bytes( 16 ) ) . '.' . $type['ext'];
	if ( ! wp_mkdir_p( $dir ) || false === file_put_contents( "$dir/.htaccess", "Require all denied\n" ) || false === file_put_contents( "$dir/index.html", '' )
		|| ! move_uploaded_file( $file['tmp_name'], "$dir/$name" ) ) {
		return new WP_Error( 'not_saved', 'Could not save your proof. Please try again.', array( 'status' => 500 ) );
	}
	return $name;
}

function artiseon_proof_url( $id ) {
	return admin_url( "admin-post.php?action=artiseon_proof&id=$id" );
}

add_action( 'admin_post_artiseon_proof', function () {
	$name = current_user_can( 'manage_options' ) ? get_post_meta( (int) ( $_GET['id'] ?? 0 ), '_artiseon_proof', true ) : '';
	$path = artiseon_proof_dir() . '/' . basename( $name );
	if ( ! $name || ! is_file( $path ) ) {
		wp_die( 'Proof not found.', '', array( 'response' => 404 ) );
	}
	nocache_headers();
	header( 'Content-Type: application/octet-stream' );
	header( 'X-Content-Type-Options: nosniff' );
	header( 'Content-Disposition: attachment; filename="proof-' . basename( $name ) . '"' );
	readfile( $path );
	exit;
} );

add_action( 'add_meta_boxes_artiseon_enquiry', function ( $post ) {
	if ( get_post_meta( $post->ID, '_artiseon_proof', true ) ) {
		add_meta_box( 'artiseon-proof', 'Proof of spend', function ( $post ) {
			echo '<a class="button" href="' . esc_url( artiseon_proof_url( $post->ID ) ) . '">Download proof</a>';
		}, null, 'side' );
	}
} );

// Deleting an enquiry for good deletes its proof too.
add_action( 'before_delete_post', function ( $id ) {
	$name = get_post_meta( $id, '_artiseon_proof', true );
	if ( $name && 'artiseon_enquiry' === get_post_type( $id ) ) {
		wp_delete_file( artiseon_proof_dir() . '/' . basename( $name ) );
	}
} );

function artiseon_save_enquiry( WP_REST_Request $r ) {
	$in = $r->get_body_params();
	if ( ! empty( $in['art_hp'] ) ) {
		return array( 'ok' => true ); // Bot. Nothing saved, and it is not told.
	}
	unset( $in['art_hp'] );

	// ponytail: per-IP limit. Behind a proxy that hides visitor IPs it is shared by everyone; raise it or use a CAPTCHA then.
	$key  = 'art_enq_' . md5( $_SERVER['REMOTE_ADDR'] ?? '' );
	$hits = (int) get_transient( $key );
	if ( $hits >= 10 ) {
		return new WP_Error( 'too_many', 'Too many enquiries. Please try again later.', array( 'status' => 429 ) );
	}

	$lines = array();
	foreach ( array_slice( $in, 0, 30, true ) as $k => $v ) {
		$v = is_scalar( $v ) ? mb_substr( sanitize_textarea_field( (string) $v ), 0, 5000 ) : '';
		if ( '' !== $v ) {
			$lines[ sanitize_key( $k ) ] = $v;
		}
	}
	$email = sanitize_email( $lines['email'] ?? '' );
	if ( empty( $lines['name'] ) || ! is_email( $email ) || empty( $lines['consent'] ) ) {
		return new WP_Error( 'invalid', 'Name, a valid email and consent are required.', array( 'status' => 400 ) );
	}
	$half = 'half' === ( $lines['offer'] ?? '' );
	if ( $half && ( ! is_numeric( $lines['spend'] ?? '' ) || $lines['spend'] < 1 || $lines['spend'] > 1e9 || ! preg_match( '/^[A-Z]{3}$/', $lines['currency'] ?? '' ) ) ) {
		return new WP_Error( 'invalid', 'Please enter your current monthly spend and its currency.', array( 'status' => 400 ) );
	}
	set_transient( $key, $hits + 1, 10 * MINUTE_IN_SECONDS );

	$proof = $half ? artiseon_save_proof( $r->get_file_params()['proof'] ?? array() ) : '';
	if ( is_wp_error( $proof ) ) {
		return $proof;
	}
	if ( $half ) {
		$lines['half_price_per_month'] = $lines['currency'] . ' ' . number_format( $lines['spend'] / 2, 2 );
	}

	$body = '';
	foreach ( $lines as $k => $v ) {
		$body .= ucfirst( str_replace( '_', ' ', $k ) ) . ": $v\n";
	}
	$body .= 'Sent from: ' . esc_url_raw( $r->get_header( 'referer' ) ?? '' );
	$title = sanitize_text_field( $lines['name'] . ( empty( $lines['company'] ) ? '' : ' - ' . $lines['company'] ) );

	kses_remove_filters(); // Already plain text. The post filter would turn & into &amp;.
	$id = wp_insert_post( wp_slash( array( 'post_type' => 'artiseon_enquiry', 'post_status' => 'private', 'post_title' => $title, 'post_content' => $body ) ) );
	if ( ! $id ) {
		if ( $proof ) {
			wp_delete_file( artiseon_proof_dir() . "/$proof" );
		}
		return new WP_Error( 'not_saved', 'Could not save the enquiry.', array( 'status' => 500 ) );
	}
	if ( $proof ) {
		update_post_meta( $id, '_artiseon_proof', $proof );
		$body .= "\nProof (administrator login needed): " . artiseon_proof_url( $id );
	}
	wp_mail( get_theme_mod( 'artiseon_recipient' ) ?: get_option( 'admin_email' ), "Website enquiry: $title", $body, array( "Reply-To: $email" ) );
	return array( 'ok' => true );
}
