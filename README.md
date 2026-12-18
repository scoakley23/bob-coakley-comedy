# Bob Coakley Comedy

The website for comedian Bob Coakley. It's built with [Astro](https://astro.build), hosted free on GitHub Pages, and edited through a simple admin form ([Pages CMS](https://pagescms.org)).

## What's in here

| Where | What it is |
|---|---|
| `src/data/shows.json` | Upcoming and past shows. Past shows move to "Recently played" automatically. |
| `src/data/videos.json` | YouTube videos. The one marked "featured" goes in the big player. |
| `src/data/site.json` | Bio (three lengths), contact info, social links, credits, topics. |
| `src/pages/index.astro` | The home page: hero, shows, videos, about, booking form. |
| `src/pages/press-kit.astro` | The press kit page for bookers. |
| `src/styles/global.css` | All styling and animation. |
| `public/images/` | Photos used on the site. |
| `public/press/` | Hi-res downloads for the press kit. |
| `.pages.yml` | Sets up Bob's admin form. |
| `.github/workflows/deploy.yml` | Publishes the site every time something changes, and once a day. |

Bob never needs to touch any of these files. He uses the admin form.

---

## Setup (about 20 minutes, one time)

### 1. Put the code on GitHub

1. Sign in to GitHub (or create a free account) and create a new repository named `bob-coakley-comedy`. It can be public or private.
2. Upload everything in this folder to it. On the repo page choose **Add file → Upload files** and drag the folder contents in, including the hidden `.github` folder and the `.pages.yml` file. You can also use git:
   ```bash
   git init && git add . && git commit -m "Bob's new site"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/bob-coakley-comedy.git
   git push -u origin main
   ```

> On a Mac, files that start with a dot are hidden in Finder. Press **Cmd + Shift + .** to show them before dragging, or use the git commands.

### 2. Turn on GitHub Pages

1. In the repo, go to **Settings → Pages**.
2. Under **Build and deployment → Source**, choose **GitHub Actions**.
3. Open the **Actions** tab and wait for "Deploy site" to turn green (about a minute). If it didn't start, click it and choose **Run workflow**.
4. The site is now live at `https://YOUR-USERNAME.github.io/bob-coakley-comedy/`. **That's the link to put on the Christmas card.**

### 3. Set up Bob's admin form

1. Go to <https://app.pagescms.org> and **sign in with GitHub**.
2. When asked, install the Pages CMS GitHub app and give it access to the `bob-coakley-comedy` repo.
3. Open the project. You'll see **Shows**, **Videos** and **Bio, contact & credits**.
4. Go to **Collaborators → Invite collaborator** and enter Bob's email. **He doesn't need a GitHub account.** He gets an email link and signs in with that address.
5. Tip: invite a second email of your own first, to see exactly what Bob will see.

**How Bob updates the site:** open app.pagescms.org (or `/admin` on his site) → **Shows** → **Add an entry** → fill in the date, venue and city → **Save**. The site updates about a minute later.

### 4. (Optional) Booking form that emails Bob directly

By default, the booking form opens the visitor's own email app with everything filled in. To have it send straight to Bob's inbox instead:

1. Go to <https://web3forms.com> and create an access key using Bob's email address (it's free).
2. In the admin form, open **Bio, contact & credits** and paste the key into **Booking form key**. Save.

---

## Moving the domain (January)

`bobcoakleycomedy.com` currently points to Hostinger. To switch it:

1. In GitHub: **Settings → Pages → Custom domain**, enter `bobcoakleycomedy.com`, and save.
2. In Hostinger, open the domain's **DNS settings**:
   - Delete the existing `A` records for `@`.
   - Add four `A` records for `@`: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - Set a `CNAME` record for `www` to `YOUR-USERNAME.github.io`
   - Check these values against GitHub's current guide: <https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site>
3. Wait for DNS to update (from minutes up to a day), then tick **Enforce HTTPS** in GitHub's Pages settings.
4. **Keep the domain registered** at Hostinger, or transfer it. You can cancel the Hostinger *website builder* plan, but not the domain itself.

Bob's email is on `coakley.com`, a different domain, so none of this affects his email.

The site adjusts its links automatically once the custom domain is set. Nothing in the code needs to change.

---

## Working on it locally

Requires Node 22+.

```bash
npm install
npm run dev      # http://localhost:4321
npm run build    # production build into dist/
```
