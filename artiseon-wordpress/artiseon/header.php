<!DOCTYPE html>
<html <?php language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo( 'charset' ); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<?php wp_head(); ?>
</head>
<body <?php body_class( is_front_page() ? 'home-bg main-home onepage overflow-x-visible' : 'home-bg overflow-x-visible' ); ?>>
<?php wp_body_open(); ob_start(); ?>
<a class="skip-link" href="#main">Skip to content</a>
<header class="header-style-one">
  <div class="header-top"><div class="container"><div class="header-top-inner"><p class="text text-center">International SEO, AEO and GEO programmes for businesses competing in modern search.</p></div></div></div>
  <div class="container"><div class="header-style-one-wrapper">
    <div class="left-area square-dot"><div class="logo-area"><a href="/" class="logo"><img src="/assets/images/artiseon/logo-dark-text.png" alt="Artiseon - Experts in SEO, AEO and GEO" width="190"></a></div><span class="square-shape top-left"></span><span class="square-shape bottom-left"></span><span class="square-shape top-right"></span><span class="square-shape bottom-right"></span></div>
    <nav class="main-nav-area" aria-label="Main"><ul class="list-unstyled wpr-desktop-menu"><?php artiseon_desktop_nav(); ?></ul></nav>
    <div class="button-area-start square-dot">
      <a href="/free-visibility-audit/" class="wpr-btn btn-primary">Request Free Audit</a>
      <div class="menu-btn d-flex d-lg-none d-md-flex d-sm-flex" id="menu-btn" role="button" aria-label="Open menu"><span class="line one"></span><span class="line two"></span></div>
      <span class="square-shape top-left"></span><span class="square-shape bottom-left"></span><span class="square-shape top-right"></span><span class="square-shape bottom-right"></span>
    </div>
    <div id="side-bar" class="side-bar"><div class="sidebar-inner">
      <div class="mobile-menu-main"><nav class="nav-main mainmenu-nav" aria-label="Mobile"><ul class="list-unstyled wpr-desktop-menu" id="mobile-menu"><?php artiseon_mobile_nav(); ?></ul></nav></div>
      <div class="button-area"><a href="/free-visibility-audit/" class="wpr-btn btn-primary">Request Free Audit</a></div>
    </div></div>
  </div></div>
</header>
<?php echo artiseon_render( ob_get_clean() ); ?>
<main id="main">
