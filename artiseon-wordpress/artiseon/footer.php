</main>
<?php ob_start(); ?>
<footer class="wpr-footer-area">
  <div class="container"><div class="section-inner border-1">
    <div class="foot-cta square-dot">
      <h2 class="second-font font-semi-bold text-normal">Ready to understand your search visibility?</h2>
      <div class="foot-actions"><a href="/free-visibility-audit/" class="wpr-btn btn-primary with-icon "><div class="inner"><div class="icon"><span class="fixed-arrow"><img src="/assets/images/icon/button-arrow-fixed.svg" alt=""></span><span><img src="/assets/images/icon/button-arrow-2.svg" alt=""></span><span><img src="/assets/images/icon/button-arrow-2.svg" alt=""></span><span><img src="/assets/images/icon/button-arrow-2.svg" alt=""></span><span><img src="/assets/images/icon/button-arrow-2.svg" alt=""></span></div></div>Request a Free Audit</a><a href="/book-a-strategy-meeting/" class="wpr-btn btn-white ">Book a Strategy Meeting</a></div>
      <span class="square-shape bottom-left"></span><span class="square-shape bottom-right"></span>
    </div>
    <div class="foot-main">
      <div class="foot-brand">
        <img src="/assets/images/artiseon/logo-light-text.png" alt="Artiseon" width="210" loading="lazy">
        <p>Artiseon is an international search visibility and AI technology company headquartered in Vadodara, Gujarat, India. We help organisations improve discoverability through SEO, AEO, GEO and AI-enabled search operations, supported by complementary automation and technology services.</p>
        <ul><li><a href="mailto:[EMAIL]">[EMAIL]</a></li><li><a href="tel:[PHONE]">[PHONE]</a></li><li>Vadodara, Gujarat, India</li></ul>
      </div>
      <nav class="foot-links" aria-label="Footer"><?php artiseon_footer_nav(); ?></nav>
    </div>
    <div class="foot-legal">
      <p>&copy; <span class="js-year">2026</span> Artiseon. All Rights Reserved</p>
      <ul><?php artiseon_legal_nav(); ?></ul>
    </div>
  </div></div>
</footer>
<button id="goTop" class="show" aria-label="Back to top"><span class="border-progress" style="--progress-angle: 360deg;"></span><span class="ic-wrap"><span class="icon"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 21V3M6 9l6-6 6 6"/></svg></span></span></button>
<?php readfile( __DIR__ . '/content/offer-popup.html' ); ?>
<?php echo artiseon_render( ob_get_clean() ); wp_footer(); ?>
</body>
</html>
