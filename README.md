# Maark Dental Specialities: website

Static website for Maark Dental Specialities, Khajaguda, Hyderabad.

## Updating content
All clinic content (doctors, treatments, prices, phone and booking link) lives in one block at the
top of the `<script>` section in `index.html`, marked **CLINIC CONTENT**.

- **Add or edit a doctor:** copy one entry in `DOCTORS` and change its fields.
- **Show a price:** set `price: "From ₹1,500"` on a treatment. Leave it `""` to hide the price.
- **Booking link:** `CLINIC.bookingUrl` points to the clinic's Saral appointment calendar.

## Publishing (free)
1. Create a GitHub account or organisation owned by the clinic, then a repository named `maark-dental-site`.
2. Upload `index.html` and this README.
3. Host the site with **Cloudflare Pages** (Connect to Git → pick the repo → no build command → output folder `/`),
   or with GitHub Pages (Settings → Pages → Deploy from branch `main`).
4. Point the domain `maarkdentalspecialities.com` at the new host (Custom domains in Cloudflare Pages,
   then update the DNS records at the domain registrar).

## Before going live
- Download the doctor photos into an `images/` folder and update the `photo` paths, so the site doesn't depend on the old WordPress site.
- Add starting prices if the clinic wants them shown.
- Confirm doctor names and qualifications with the clinic.
