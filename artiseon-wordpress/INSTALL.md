# Artiseon on WordPress

## Install

1. Start with a new, empty WordPress site (WordPress 6.4 or later).
2. Go to **Appearance > Themes > Add New Theme > Upload Theme** and choose `artiseon-theme.zip`. The file is about 12 MB. If your host refuses it, ask them to raise the upload limit, or unzip it into `wp-content/themes/` by FTP.
3. Click **Activate**. This creates every page, the menus, the homepage setting, the web addresses and the search titles.

Activation only adds pages that do not exist yet, but it does change the site title, homepage and post address format. Do not try it on a live site you want to keep as it is.

## Before you go live

Open **Appearance > Customize > Artiseon details** and fill in:

- contact email (until then the site shows `[EMAIL]`)
- phone, only if it changes from +91 91044 88859
- booking calendar link
- the address that should receive form enquiries

Then send yourself a test enquiry. If the email does not arrive, install an SMTP plugin. The enquiry is still saved in WordPress.

The Privacy Policy and Cookie Policy describe the site as it ships: no analytics, no advertising tags, no visitor cookies. Update both pages before you add any of those, a booking tool or a new form. Have a lawyer review them, and add the registered company name and address. There is no Terms page.

## Where to change things

| What | Where |
|---|---|
| Text and images on a page | **Pages**. Each section is a named block of HTML. Open List View to find it by name. |
| Search title, description, structured data | The **Search appearance** box below each page |
| Main menu, footer links | **Appearance > Menus**. The line under a dropdown title is that item's **Description** (tick it in Screen Options to see the field). |
| Blog articles | **Posts**. Published articles appear on the Insights page. |
| Form enquiries | **Enquiries** (administrators only) |
| Half-price requests | **Enquiries** too. Each one shows the spend, half of it, and a **Download proof** button. |

## Speed

Turn on your host's page cache (LiteSpeed Cache, for example). Avoid page builders: the site does not need one.
