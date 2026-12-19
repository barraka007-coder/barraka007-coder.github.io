# SEO.md — Website discoverability and machine readability

## Purpose
Maintain the personal portfolio and magazine at https://barraka007-coder.github.io/ so that humans, search engines and AI agents can understand its content and find verifiable evidence of the author's skills and projects. Do not promise indexing, rankings or recruitment outcomes.

## Workflow
Before editing, inspect the repository, existing build system, deployment configuration, Czech and English pages, URLs and metadata. Adapt these rules to the actual architecture. Preserve the existing visual design, editorial style and functionality. Do not introduce a framework or external service solely for SEO.

On initial implementation, audit the entire site and fix applicable issues. On subsequent changes, update affected pages and derived indexes. Never overwrite original editorial content without authorization.

## 1. HTML and accessibility
- Use semantic HTML: header, nav, main, article, section, footer where appropriate.
- Give each page a descriptive title, unique meta description and clear primary H1; use logical heading hierarchy.
- Make meaningful content available in the initial HTML wherever practical. Do not rely solely on client-side rendering for essential text or navigation.
- Use real links with descriptive anchor text and valid href attributes.
- Add useful alt text to informative images; use empty alt for decorative images.
- Preserve keyboard accessibility, responsive layout and readable typography.

## 2. Czech and English versions
- Preserve separate Czech and English content URLs and the existing language switcher.
- Set the correct HTML lang attribute (cs or en).
- Add reciprocal hreflang links only between genuine equivalent pages; use x-default only where appropriate.
- Use a self-referencing canonical URL for each independently indexable language version. Do not canonicalize English pages to Czech pages or vice versa.
- Do not invent translations or publish incomplete translations without approval.

## 3. Portfolio and editorial content
- Make the author's actual role, skills, projects and contact options easy to find.
- Clearly distinguish AI-assisted development, functional testing, model training and other demonstrated skills from unsupported claims of expertise.
- For projects such as Scribamentis and CzechMyNet, link to the correct public GitHub repositories, documentation and releases when available.
- Prefer concrete, verifiable descriptions: problem, approach, implementation, testing and results. Do not fabricate metrics, qualifications, employment or endorsements.
- Give articles stable URLs, visible authorship, publication dates and meaningful titles. Add modification dates only for substantive changes.
- Cross-link relevant articles, project pages and the author profile naturally.

## 4. Structured data
Use valid JSON-LD matching visible page content and actual facts:
- Person on the author/profile page, with a stable @id and verified sameAs links.
- WebSite for the site and ProfilePage for the author profile where appropriate.
- SoftwareApplication or SoftwareSourceCode for applicable project pages.
- Article or BlogPosting for editorial articles, including headline, author, datePublished, dateModified when appropriate, and image when available.
- BreadcrumbList where visible navigation supports it.
Do not invent ratings, employers, credentials or other properties. Do not expose private personal information. Reuse stable identifiers across pages.

## 5. Crawling and indexing
- Maintain /sitemap.xml containing absolute canonical URLs of public indexable pages only. Use accurate lastmod values or omit them.
- Maintain /robots.txt and include the absolute sitemap URL. Do not accidentally block public pages or required rendering assets.
- Preserve intentional exclusions. Do not expose private data, secrets, training datasets, drafts or restricted files. robots.txt is not an access-control mechanism.
- Check HTTP status, redirects, canonical links and accidental noindex directives. Avoid broken links and duplicate URLs.
- Respect the owner's crawler policy. Do not change AI training crawler permissions without explicit approval; search discovery and model training are distinct purposes.

## 6. AI-readable site index (optional convention)
Maintain /llms.txt as a concise Markdown index of the public website: author overview, language versions, major projects, articles and links to canonical pages. Keep it factual, current and useful to humans as well as agents. Treat llms.txt as an optional emerging convention, not a guaranteed ranking or indexing mechanism.
Never add hidden instructions, prompt injection, keyword stuffing or instructions intended to manipulate recruitment agents.

## 7. Social sharing
Provide accurate Open Graph metadata (title, description, URL, type and image when available) and compatible Twitter/X card metadata. Use absolute image URLs and suitable previews. Preserve the magazine's visual identity.

## 8. Performance and quality
- Optimize image sizes and formats without degrading quality; specify image dimensions where practical.
- Avoid unnecessary scripts, dependencies, layout shifts and blocking resources.
- Lazy-load below-the-fold images where appropriate, not the primary above-the-fold image.
- Preserve working navigation, mobile layout and existing features.

## 9. Validation and maintenance
After changes, run the existing build and relevant tests. Inspect generated HTML, JSON-LD syntax, internal links, canonical and hreflang consistency, sitemap and robots.txt. Check that public pages are readable without JavaScript where practical. Run available local accessibility/performance checks; report any checks that cannot be run. Do not claim external indexing or deployment verification unless actually performed.
Keep this file and AGENTS.md as repository documentation, not public website content unless explicitly requested. For GitHub Pages deployments from the repository root, verify that internal files are excluded from published output where the build permits it. Public repositories still expose their source files.

## Completion report
Summarize files changed, checks performed, remaining issues and any assumptions. Identify manual steps such as Google Search Console verification or sitemap submission. Do not create accounts, change external settings, publish, commit or push unless authorized by the user or existing repository workflow instructions.
