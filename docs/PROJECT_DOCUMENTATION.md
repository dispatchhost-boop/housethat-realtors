# HouseThat Realtors — Project Documentation

This guide is for the site owner and staff. It covers the website, the admin UI, the CRM, the order for publishing content, local setup, and database rules.

Passwords, tokens, and seed SQL are not included in this document.

## 1. What this project is

HouseThat Realtors is a Django project with two parts:

- **Public website** — customers browse properties, locations, builders, insights, and forms here.
- **Staff CRM** — the team manages leads, site visits, properties, and website content at `/dashboard/`.

The code is split across three apps:

- `realty` — public website, catalog, leads, and content models
- `crm` — staff dashboard, roles, and login
- `seo` — sitemap, redirects, and security headers

`/admin/` sends staff to the CRM login or dashboard. Day-to-day work happens at `/dashboard/`.

## 2. Run it locally

On Windows, open PowerShell in the project folder `d:\Housethat-Realtors`.

First-time setup:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Daily server:

```powershell
py manage.py runserver
```

Then open these pages:

- Homepage: http://127.0.0.1:8000/
- CRM: http://127.0.0.1:8000/dashboard/
- Staff login: http://127.0.0.1:8000/dashboard/login/
- Sitemap: http://127.0.0.1:8000/sitemap.xml
- Robots: http://127.0.0.1:8000/robots.txt

If port 8000 is busy, run `py manage.py runserver 127.0.0.1:8080`.

The simplest way to add a staff user is **Team and Roles** in the CRM. A Super Admin can create an employee there and assign a role.

## 3. Public website pages

The header includes Home, Properties, Projects, Insights, builders, and contact links. In the Properties menu, **Luxury Residencies** opens residential listings.

| Page | URL |
|---|---|
| Homepage | `/` |
| Property listing | `/properties/` |
| Property detail | `/properties/<slug>/` |
| Property showcase | `/project/<slug>/` |
| Sector / location page | `/locations/<slug>/` |
| Builders | `/builders/` |
| Builder page | `/builders/<slug>/` |
| Insights | `/insights/` |
| Article | `/insights/<slug>/` |
| Web stories | `/web-stories/` |
| About | `/about-us/` |
| Contact | `/contact-us/` |
| Compare | `/compare/` |
| Favorites | `/favorites/` |
| Terms | `/terms-and-conditions/` |
| Privacy | `/privacy-policy/` |
| Disclaimer | `/disclaimer/` |

The canonical public URL for a property is `/properties/<slug>/`. Cards, search, favorites, compare, and the CRM “view on website” link all use this URL.

`/project/<slug>/` is a separate showcase page. It shows inventory and construction updates. For search engines, its canonical URL is `/properties/<slug>/`, and the page stays `noindex`.

A property slug can be as long as the title, up to 180 characters. If the slug is left blank, it is built from the title. An older short unique slug redirects to the new full slug.

Only published projects appear on the public site, in search, and in the sitemap. Draft, unpublished, and archived projects stay off the public site.

The homepage shows an empty state until catalog data is published. The site does not invent inventory, reviews, or figures.

## 4. Order for adding content

Follow this order in the CRM:

1. **Locations** — create the sector or location first. A project is linked to this location.
2. **Builders** — create the developer record.
3. **Projects** — add the property, upload images and floor plans, then publish.
4. **Articles** — Insights blogs and web stories.

Optional records:

- Amenities
- Approved testimonials
- Site settings: phone, WhatsApp, map, hero image
- Website pages: heading, text, and photo for the homepage and other pages

Publish rules:

- Mark a project **featured** to pin it on the homepage.
- Set the status to **New Launch** for the launches strip.
- Enter RERA and `verified_at` only after verification is documented.
- A testimonial appears publicly only after it is approved.
- Create a project as a draft. Publish it after specs, amenities, images, floor plans, and placement are ready.
- Archive a project to remove it from the public site.

Sector page content is edited under **Locations**: hero, sections, gallery, FAQs, connectivity, and SEO. This is separate from the SiteSection system.

## 5. Explore by Location on the homepage

Homepage location cards come from **Location** records where **Show on homepage Explore by Location** (`is_featured`) is on.

CRM path: **Properties → Locations**. A new location is created at `/dashboard/locations/new/`. Edit it at `/dashboard/locations/<slug>/`.

**Website pages → Home · Locations** only sets the section heading, text, photo, button, and visibility. Location cards are not created there.

Order:

- A lower `display_order` appears first.
- After that, the location with more live projects, then the name.

On desktop, 4 featured cards stay in one row. When there are 5 or more cards, the row auto-scrolls about every 4.5 seconds. Scrolling pauses on mouse hover. Phone and tablet show fewer cards, so scrolling can start before the fifth card.

If a location has no photo, the card shows a plain background.

## 6. Location map

The location form has one map input: a Google Maps iframe.

Open the location in Google Maps, choose **Share → Embed a map**, then paste the iframe or embed URL. On save, the pin is read from that iframe.

The location form does not have separate latitude and longitude boxes. Saving with an empty iframe also clears the pin.

The embed URL must be https Google Maps, and it must include `/maps/embed` or `output=embed`.

## 7. Admin UI

The staff admin is the CRM. Login is at `/dashboard/login/`. Django `/admin/` is not used for daily work. A Super Admin can open **Django admin** from the profile menu.

This guide is also shown inside the CRM. Open **Documentation** from the profile menu, or from the left menu under **Users and Settings → Documentation**. The page URL is `/dashboard/documentation/`.

### Login screen

The screen has two parts. The dark panel on the left shows the HouseThat logo and the “Staff workspace” text. The white card on the right is **Staff sign in**.

The card contains:

- Username
- Password
- **Sign in** button
- **Forgot password?**
- **View website**

A wrong username or password shows a red banner. After 5 failed attempts, a lock banner appears: wait 15 minutes, or reset the password.

### Dashboard layout

After login, three areas are visible:

- **Left sidebar** — logo, menu groups, and the **Need help?** card at the bottom
- **Top bar** — search, calendar, bell, and profile
- **Main area** — the content of the current page

The top bar search can find leads, customers, phone numbers, and email addresses. The shortcut is **Ctrl K**. The bell shows unread notifications. The profile menu contains:

- View website
- Documentation
- Account security
- Change password
- Django admin, for Super Admin only
- Sign out

On phone and tablet, the sidebar opens from the hamburger button. The logo appears in the top bar.

### Dashboard home

`/dashboard/` shows the **Welcome back** heading. The date range options are Last 7 days, Last 30 days, This month, Last 90 days, and Custom range. **Add New** creates a new lead.

Below that are KPI cards, the **Leads Overview** line chart, **Lead Source Breakdown**, **Recent Enquiries**, and **Upcoming Site Visits**. Clicking a card opens the related list.

### Left menu

Each item is shown or hidden according to the role.

**Properties**

- All Properties, Add Property, Property Images, Floor Plans
- Amenities, Projects, Builders, Locations

**CRM and Leads**

- All Leads, New Leads, Contacted
- Site Visit, Converted, Not Interested
- Follow-up Tasks, CRM Pipeline

**Insights and Blogs**

- Blogs, Categories, Web Stories, Media Library
- Testimonials, SEO Manager, Global SEO Settings

**Analytics**

- Reports, Automation, Activity

**Users and Settings**

- Team and Roles, Website pages, Security Log, System Check, My Security, Documentation

Roles:

| Role | What this role can do |
|---|---|
| Super Admin | Full CRM, team, security log, website, and settings. Super Admin comes from `is_superuser`. |
| Manager | All leads, assignment, site visits, follow-ups, and reports. Can edit locations and projects where permitted. |
| Sales Agent | Only assigned leads. Notes, stage, follow-up, and site visit. Cannot open team admin. |
| Content Editor | Projects, builders, locations, amenities, images, articles, and web stories. Does not assign leads. |
| SEO Manager | SEO fields on projects and content, and the SEO Manager screens. |

The dashboard opens only when the account is active, `is_staff` is on, and the user is a Super Admin or has dashboard permission.

After 5 failed login attempts, a 15-minute lock can apply. If the password is forgotten, use **Forgot password?** on the login page. The email is sent only when SMTP is configured on the server.

### Properties screens

**All Properties** has the heading **Properties Management**. The tabs are All active, Drafts, Pending review, Published, and Archived. Search and filters cover location, builder, property type, construction, and website slot. The gold **Add Property** button opens a new form.

Property editor tabs follow the website order:

| Tab | What is filled on this tab |
|---|---|
| Overview | Short line, full overview, and highlight bullets |
| Details | Title, builder, location, type, area, price, RERA |
| Price & Plans | Floor plan, area, and price for each BHK |
| Amenities | Facilities such as pool, gym, and parking |
| Gallery | Cover photo and gallery. The first image is the cover |
| Location | Google Maps iframe. The pin is saved from this embed |
| Builder | Builder name comes from Details. Logo and About are edited on the builder profile |
| Specifications | Finish and construction rows |
| Video & brochure | Walkthrough video and brochure PDF |
| SEO | Title, keywords, H1, alt, OG, FAQs |
| Website slots | Where the published project appears. A lower order shows first |
| Publish | Send for review, or publish |

A new property is saved from **Details** first. The other tabs open after that. The editor header has **History**, **Live page** or **Preview**, and **Delete**. The Problems box shows which tab is incomplete.

**Property Images** is the media library. **Floor Plans** is the inventory list. **Amenities** is the catalog. **Builders** and **Locations** have their own lists.

### Location form UI

Open a sector from **Locations**. The heading is **Sector Page Manager**. **View on website** and **Delete** are at the top.

Form panels, from top to bottom:

1. **Homepage · Explore by Location** — Featured checkbox and display order
2. **Location Details** — name, country, state, city, area, address, postal code
3. **Map & Contact** — Google Maps iframe, phone, Google Business URL. A map preview appears after save
4. **Hero banner & overview** — photo, hero title, eyebrow, summary, about, highlights, video, service areas, hours
5. **Advantages, infrastructure & landmarks**
6. **Section visibility & order** — show or hide public page blocks, and set section order
7. **Location SEO** — title, description, canonical
8. **Location Schema** — automatic schema switch
9. **Save Sector Settings**
10. **URL options** — slug, and a 301 redirect when the slug changes

Extra lists below the form:

- Frequently asked questions, maximum 10
- Nearest Connectivity
- Sector image gallery, maximum 24
- Sourced price records

**Cancel** and **Save location** are at the bottom.

### Leads and visits UI

**All Leads** is a list. **CRM Pipeline** shows stages in columns. Opening a lead shows these tabs: Overview, Interested properties, Follow-ups, Site visits, Documents, Activity timeline.

The lead page has **Assign agent**, **Schedule visit**, and **Convert to client** buttons.

**Site Visit** has both a list and a calendar. A new visit records the lead, project, agent, date and time, status, notes, feedback, and next action.

**Follow-up Tasks** records the title, due date, priority, assignee, and notes.

### Insights, website, and team

**Blogs** and **Web Stories** are separate lists. The article form includes content, image, and SEO. **Categories**, **Media Library**, **Testimonials**, **SEO Manager**, and **Global SEO Settings** are in the same group.

**Website pages** edits the text and photos of public pages. The pages are:

- Home
- All Properties, Buy Properties, Commercial Properties, Luxury Residencies
- New Launch, Pre Launch, Ready to Move
- Blogs and Insights, Market Updates, Case Study, Web Stories
- About Us, Contact Us, Builders list, Compare Properties
- Terms and Conditions, Privacy Policy, Disclaimer

On the Home page you can edit the hero, search bar, trust cards, featured projects, Explore by Location heading, Why Choose, launches, catalog, numbers strip, reviews, insights, visit band, company name, browser tab, and map and social links.

The Contact page has phone, email, address, WhatsApp, map iframe, hours, and FAQs. The contact banner map pin uses latitude and longitude fields.

**Team and Roles** lists staff: member, role, two-step, last sign-in, and status. **Add staff** creates a new account. Edit and **Reset password** are done here.

**Reports**, **Automation**, **Activity**, **Security Log**, **System Check**, and **My Security** have their own pages. System Check is visible only to Super Admin.

## 8. Leads and site visits

Enquiry, callback, and **Schedule a Visit** forms on the website create a **Lead** in the CRM.

The Schedule a Visit popup asks for name, phone, and email, and sets the lead intent to `site_visit`. This popup does not create a confirmed calendar appointment by itself.

Sales flow:

1. The manager opens the new lead in **Leads**.
2. The lead is assigned to a Sales Agent.
3. The agent adds a note, a call note, a follow-up task, and updates the stage.
4. The site visit is scheduled inside the CRM: project, agent, date, and time.
5. The visit appears on the **Site visits** calendar.
6. Later the status is set to Confirmed, Rescheduled, Completed, Cancelled, or No show.

Leads can be archived and restored. The CRM has no route to permanently delete a lead.

Calls and WhatsApp are manual. The CRM does not send SMS, WhatsApp, or email by itself.

Follow-up reminders run with `python manage.py crm_run_automation`. This creates an in-app notification. It does not send SMS or WhatsApp.

The newsletter form saves the email. The unsubscribe link is `/newsletter/unsubscribe/<token>/`.

## 9. Database

`config/settings.py` chooses the database as follows:

- If `DATABASE_URL` starts with `postgres`, **PostgreSQL** is used. This is for the live server.
- Otherwise the local file **`db.sqlite3`** is used. This is for development.

These items are not committed to Git:

- `.env`
- `db.sqlite3`
- `media/` uploads
- `backups/`

`scripts/seed_admin.sql` contains login details. Do not commit this file to Git.

Local backup commands are in `docs/BACKUP_AND_RESTORE.md` and `docs/PRODUCTION.md`. Restore a production database only after a rollback plan is written.

## 10. Logo

The public header shows the HouseThat wordmark on laptop and tablet. The phone header shows only the HT mark.

The footer shows the light wordmark on the dark background.

The CRM sidebar uses the light wordmark. When the sidebar is collapsed, the HT mark is shown. On a smaller screen the top bar shows the wordmark, and on phone it shows the mark.

The dark side panel on the login page uses the light wordmark. The dark wordmark appears on the card when the side panel is hidden.

Logo files are in `realty/static/realty/img/brand/`.

## 11. Further technical documents

This document is for daily work. Deploy, backup, and earlier reports are in these files:

- [README.md](../README.md) — short notes for local run and publishing content
- [CRM_BUSINESS_WORKFLOW_GUIDE.md](CRM_BUSINESS_WORKFLOW_GUIDE.md) — staff workflow
- [PROJECT_URLS.md](PROJECT_URLS.md) — canonical and showcase URL policy
- [PRODUCTION.md](PRODUCTION.md) — production environment, backup, restore
- [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) — deploy steps
- [BACKUP_AND_RESTORE.md](BACKUP_AND_RESTORE.md) — local backup
- [POSTGRESQL_MIGRATION_GUIDE.md](POSTGRESQL_MIGRATION_GUIDE.md) — SQLite to PostgreSQL

On production, set `DJANGO_ENV=production` and a long `DJANGO_SECRET_KEY`. Do not write real secrets into the repository.
