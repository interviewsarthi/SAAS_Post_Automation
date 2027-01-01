# Interview Sarthi: auto brief
Generated 01 January 2027 from 40 pages of https://interviewsarthi.com.

## One line
Interview Sarthi provides four desktop and web software tools to find and apply to jobs in India, run spoken practice interviews, deliver real-time resume-grounded answers during live calls, and assist in client meetings.

## What it does, in detail
Interview Sarthi is built by AI Sarthi Tech and consists of four main tools covering the job search lifecycle and workplace communication:

* **Apply Sarthi:** A job-search platform and Windows desktop app. It matches a candidate's CV against postings on Naukri, LinkedIn, Indeed, Shine, Foundit, and company career portals (Greenhouse, Lever, Ashby, SmartRecruiters). It runs in an actual browser window to fill application forms using saved user information, tailors CV wording to role keywords without fabricating experience, and submits forms automatically or leaves them for the user to review. It also includes a free in-browser ATS resume checker.
* **Prep Sarthi:** A browser-based AI mock interviewer for phones and computers. It conducts spoken practice interviews lasting 8 to 60 minutes based on the candidate's CV and the job description, asks oral follow-up questions, and provides diagnostic practice scores and feedback reports.
* **Live Sarthi:** A live interview assistant available as a Windows desktop application or via a mobile browser placed next to a laptop. It listens to interviewer questions through the microphone or laptop speaker and displays CV-grounded answer suggestions, typically within about one second, across English, Hindi, and Hinglish. It does not speak for the candidate or insert a bot into the call.
* **Meeting Sarthi:** A Windows application for workplace client meetings on Teams, Zoom, Google Meet, and other platforms. It provides live captions, suggests replies from saved project notes, and compiles post-call summaries and action items without an extra bot joining the call.
* **Job Hunt Pack:** A bundled offering available in India combining Apply Sarthi, Prep Sarthi, and Live Sarthi under one 30-day shared access period.

## How it works (technology, privacy, requirements)
* **System requirements:** Live Sarthi and Apply Sarthi Windows apps require Windows 11 or Windows 10 (version 2004 update or newer). Live Sarthi mobile and Prep Sarthi run directly in modern mobile browsers (Android and iOS).
* **AI engine and API keys:** Live Sarthi (Windows and paid phone), Apply Sarthi, and paid Prep Sarthi rely on the user providing their own free Google API key (via Google AI Studio). Prep Sarthi's 7-minute free demo and Live Sarthi's phone sample demo require no API key or account creation.
* **Screen sharing and visibility:** On Windows 10 (2004+) and Windows 11, Live Sarthi's answer window utilizes supported Windows capture-exclusion APIs so it remains hidden during screen-sharing sessions. The site explicitly notes it does not hide from every third-party recording tool and must be tested beforehand.
* **Audio setup:** Phone-based Live Sarthi requires the laptop call audio to play aloud through speakers (wired earphones cannot be used on the laptop) so the phone microphone can capture the interviewer's voice.
* **Privacy and security:** Apply Sarthi runs forms in a local browser session on the user's PC. Job board passwords remain strictly local and are never sent to external servers. The free ATS resume checker runs client-side in the browser via PDF.js and Mammoth; resume documents are not uploaded or saved on servers for that tool. Live Sarthi Windows installers are openly published on GitHub with public version histories.

## Pricing (exact numbers and terms as published)
Passes are one-time payments and never renew automatically (no auto-debit).

* **Live Sarthi:**
  * Free trial: 30 minutes free per Windows PC (no credit card or account required), or a free demo on a phone.
  * 2-Day Pass: ₹199 (unlimited use, 1 device, includes phone access).
  * 1-Month Pass: ₹399 (unlimited use, 2 devices, includes phone access).
  * Terms: Windows pass must be activated within 30 days of purchase; pass duration begins at first activation. User covers any separate Google API limits.
  * Refund policy: Full refund on the first pass if requested by email within 7 days of purchase, even if used. Later passes eligible within 7 days only if technical failure persists after support assistance.
* **Prep Sarthi:**
  * Free trial: 7-minute free practice demo with feedback report, no sign-up or API key needed.
  * Paid passes: Starting from ₹99 (valid for 30 days starting immediately at purchase).
* **Apply Sarthi:**
  * Free trial: First 20 sent applications free once (uses own Google key; free plan includes 3 recruiter emails per day). ATS resume checker and CV tailoring tool are completely free.
  * 30-Day Pass: ₹99 for 30 days (unlimited applications within safe daily site limits, paid once).
* **Meeting Sarthi:**
  * Free tier: Free live captions and recaps, plus 30 minutes of live answers per PC.
  * Paid passes: Starting from ₹399. Strictly no refunds after purchase.
* **Job Hunt Pack:**
  * Bundle: From ₹499 for 30 shared days in India combining Apply Sarthi, Prep Sarthi, and Live Sarthi.

## Who it is for
* Freshers and college graduates preparing project explanations and seeking initial tech/corporate jobs in India.
* Experienced professionals and career changers who want structured, role-specific vocabulary for applications and interviews.
* Job seekers returning to the workforce after an employment gap rehearsing career introductions.
* Active candidates applying across high-volume Indian job boards (Naukri, Foundit, Shine, LinkedIn, Indeed) and global ATS portals.
* Working professionals and contractors taking client calls in English, Hindi, or Hinglish who need live transcription and note support.

## Problems it solves
* **Aggregator dead ends:** Filters out expired listings; the site notes that only 5.7% of Indian job postings list closing dates, leading candidates to waste effort applying to closed positions.
* **Missing salary and requirements data:** Overcomes lack of structured search filters where 80.1% of Indian listings omit salary details and 80.7% omit explicit years of experience.
* **ATS parsing failures:** Diagnoses formatting errors (two-column layouts, table formatting, images, headers/footers) that prevent applicant tracking systems from indexing candidates.
* **Generic CV dilution:** Tailors resume phrasing to match specific job posting keywords without inventing experience.
* **CV hallucination risks:** Eliminates fake numbers and claims generated by uncontrolled AI tools by strictly enforcing a source-grounding rule in code.
* **Account bans and bot flags:** Avoids platform restrictions on job sites by using real local browser sessions, keeping modest daily paces, and leaving CAPTCHA and human checks to the user.
* **Interview performance anxiety:** Supplies immediate CV facts and phrasing under pressure without lag or bot intrusion.

## Differentiators and proof points (only what the site states)
* **True browser automation for India:** Operates in a real browser window on Windows, allowing it to navigate Naukri and Foundit which systematically block headless browsers and raw HTTP scraping requests.
* **Hardcoded anti-fabrication safety:** The code explicitly checks rewritten bullet points against the original CV. If an AI rephrasing introduces an unverified number, date, or claim, it is automatically discarded in favor of the original text.
* **Strict local security:** Job site logins and passwords stay on the local device; passwords are never routed through remote servers.
* **Single independent developer accountability:** Built and supported by one named independent software developer in India under AI Sarthi Tech; support emails are answered directly by the person writing the code.
* **Public GitHub releases:** Live Sarthi Windows installers are published on public GitHub releases with open version logs.
* **Local browser-only ATS checker:** Resume analysis occurs directly in client memory via PDF.js and Mammoth without server file uploads.
* **Screen capture protection:** Answer prompts hide during screen-share modes on supported Windows versions (Windows 10 2004+ and Windows 11).
* **Data-backed assertions:** Backed by proprietary data from Apply Sarthi's database of 60,975 active Indian postings (analyzed September 2026).

## Voice, tone and words the site uses
* **Tone:** Plainspoken, candid, practical, cautious, highly skeptical of generic tech hype.
* **Key words and phrases:**
  * "Charioteer or guide" (explaining the Sanskrit meaning of *Sarthi* / सारथी).
  * "Safe daily limit".
  * "Fill and send" vs "Fill only".
  * "For you to finish".
  * "Grounding" / "Answers from your CV".
  * "No bot joining the call".
  * "Parsers, not judges".
  * "Volume against aim".

## Words and claims the site avoids or warns about
* **No guaranteed outcomes:** The site explicitly avoids promising that any tool will guarantee an interview, job offer, ATS passing score, or recruiter response.
* **Warnings against bulk blast tools:** Warns against products offering "1,500 applications a day", explaining that high daily application volume triggers site bans and bunches 20 unread applications on a single recruiter screen.
* **Rejection of CV fabrication:** Warns against tools that invent numbers, metrics, qualifications, or company history.
* **Warnings against ATS myths:** Denounces claims that "ATS rejects 75% of resumes automatically", white-text keyword stuffing tricks, and proprietary "one-size-fits-all" ATS templates.
* **Ethics and permissions:** Explicitly warns users to use Live Sarthi only where the employer, interviewer, or assessment rules permit live assistance.
* **Third-party limits:** Warns that a Live Sarthi pass does not lift or manage Google API quotas, nor does an Apply Sarthi pass bypass job board rate limits.

## Links worth pointing to (URL: what it is)
* https://interviewsarthi.com: Main homepage detailing the Live Sarthi interview assistant, core features, pricing, and app overview.
* https://interviewsarthi.com/about.html: Company overview, developer background, philosophy, contact details, and platform links.
* https://interviewsarthi.com/apply/: Overview of Apply Sarthi, feature explanations, Windows app download, and workflow walkthrough.
* https://interviewsarthi.com/apply/ats-resume-checker/: Free client-side ATS resume scanner and scoring tool.
* https://interviewsarthi.com/apply/ats-resume-checker/data-analyst.html: Role-specific ATS resume check and Indian job market keyword analysis for data analysts.
* https://interviewsarthi.com/apply/ats-resume-checker/data-scientist.html: Role-specific ATS resume check and skill breakdown for data scientists and AI/ML engineers.
* https://interviewsarthi.com/apply/ats-resume-checker/devops-engineer.html: Role-specific ATS check for DevOps and cloud engineers.
* https://interviewsarthi.com/apply/ats-resume-checker/finance-accounts.html: Role-specific ATS check for accounting and finance specialists.
* https://interviewsarthi.com/apply/ats-resume-checker/frontend-developer.html: Role-specific ATS resume scanner for front-end developers.
* https://interviewsarthi.com/apply/ats-resume-checker/product-manager.html: Role-specific ATS resume tool for product and project managers.
* https://interviewsarthi.com/apply/ats-resume-checker/qa-engineer.html: Role-specific ATS tool for QA and test automation engineers.
* https://interviewsarthi.com/apply/ats-resume-checker/software-engineer.html: Role-specific ATS resume tool for software engineers.
* https://interviewsarthi.com/apply/auto-apply-jobs-india.html: Comprehensive breakdown of auto-apply tool categories and technical challenges on Indian boards.
* https://interviewsarthi.com/apply/best-auto-apply-tools-india.html: Feature and pricing comparison between Apply Sarthi and eight rival tools.
* https://interviewsarthi.com/apply/is-auto-apply-safe.html: Detailed analysis of safety risks, account bans, duplicate applications, and CV hallucinations.
* https://interviewsarthi.com/apply/job-application-statistics-india.html: Empirical research dataset based on 60,975 Indian job postings.
* https://interviewsarthi.com/apply/guides/: Library of job application and resume formatting guides.
* https://interviewsarthi.com/apply/guides/ats-resume-format-india.html: Step-by-step formatting guidelines to prevent parser errors in India.
* https://interviewsarthi.com/apply/guides/naukri-auto-apply.html: Practical guide to automated applications on Naukri.com using Windows.
* https://interviewsarthi.com/apply/guides/why-no-interview-calls.html: Troubleshooting checklist for candidates facing rejection or silence.
* https://interviewsarthi.com/apply/vs-aiapply.html: Direct comparison between Apply Sarthi and AIApply.
* https://interviewsarthi.com/apply/vs-arya-mentoria.html: Direct comparison between Apply Sarthi and Arya by Mentoria.
* https://interviewsarthi.com/apply/vs-jobright-ai.html: Direct comparison between Apply Sarthi and Jobright AI.
* https://interviewsarthi.com/apply/vs-lazyapply.html: Direct comparison between Apply Sarthi and LazyApply.
* https://interviewsarthi.com/ai-interview-assistant-india.html: Evaluation criteria and usage guidelines for live and mock AI interview tools in India.
* https://interviewsarthi.com/ai-interview-statistics-india.html: Critical assessment of AI adoption metrics and employment statistics in India.

## Frequently asked questions (as answered on the site)
* **What is the difference between Apply Sarthi and Live Sarthi?**
  They handle two different parts of the job search. Apply Sarthi is a Windows app that finds open jobs, tailors CV wording, fills forms, and sends applications. Live Sarthi provides live, resume-grounded assistance during the interview itself in English, Hindi, or Hinglish.
* **Do I need to pay to use Apply Sarthi?**
  Not initially. The first 20 sent applications are completely free using your own free Google key. A 30-Day Pass costs ₹99 for unlimited applications within each site's safe daily limits.
* **Is the ATS resume checker free and does it upload my file?**
  It is completely free with no account or sign-up needed. Files are read locally inside your browser tab using PDF.js and Mammoth; files are never uploaded, stored, or transmitted to any server.
* **Does a high ATS score guarantee an interview?**
  No. It indicates that the checker found the formatting and keyword elements it evaluates. Employer screening criteria differ, and calls depend on candidate fit, qualifications, and competition.
* **Can you auto-apply on Naukri, and will an account get banned?**
  Yes, via Apply Sarthi on Windows. Apply Sarthi limits daily submissions to a modest pace and never solves CAPTCHAs, but no tool can guarantee an account will never face restrictions.
* **Why do 200 job applications often receive zero replies?**
  Usually because postings were already closed (only 5.7% list closing dates), one generic CV was sent to all listings, the candidate lacked critical stated requirements, the file format scrambled in the parser, or submissions were concentrated solely on hyper-competitive boards.
* **Can recruiters tell an application was completed by AI?**
  Not from the form submission itself. Recruiters spot disconnected resumes, identical documents across distinct roles, or sudden clusters of simultaneous applications.
* **Can Live Sarthi answer on a Mac?**
  Yes, by running Live Sarthi in a phone browser placed next to the Mac laptop while call audio plays over the laptop speakers.
* **What happens if Google hits a quota limit during Live Sarthi?**
  You must wait for your quota to reset in Google AI Studio. A Live Sarthi pass covers the software license, not Google's separate API tier limits.

## Content angles suggested by the site's own pages
* **The Reality of Indian Job Postings:** Break down the 60,975-job dataset revealing that 80.1% of postings give no salary and 94.3% give no closing date, explaining why freshness filters matter more than pay filters.
* **The Ghost Job Trap:** Explain why candidates applying to two-week-old aggregator postings are likely applying to closed roles, and demonstrate how to verify roles on primary career pages.
* **Why Bulk 1,500/Day Tools Hurt Applicants:** Show what ATS deduplication looks like from a recruiter's perspective when 20 identical applications arrive in three minutes under one email.
* **The Five-Minute ATS Plaintext Paste Test:** Provide a simple tutorial showing how copying a PDF into Notepad catches broken tables, inverted columns, and missing headers faster than paying for templates.
* **Bangalore vs. Other Tech Hubs:** Highlight that Bangalore holds more open postings than Delhi NCR, Hyderabad, and Mumbai combined.
* **Resume Hallucination in AI Assistants:** Warn job seekers about how generic LLMs invent numbers (e.g., changing "improved metrics" to "cut costs by 40%") and explain the danger during live technical grilling.
* **Hinglish and Bilingual Interview Preparation:** Share tips on answering technical questions that alternate fluidly between English and Hindi.

## Open questions the owner should confirm
* **Pricing consistency across pages:** Prep Sarthi is noted as starting at ₹99 on several comparison pages, but specific duration and tier structures (e.g., number of sessions or minutes included) are not itemized on the main pages.
* **Meeting Sarthi subscription durations:** Meeting Sarthi plans are listed as starting from ₹399, but the exact valid duration (e.g., 1 month vs single pass) and feature breakdown are not stated in the general copy.
* **Job Hunt Pack inclusions:** The pack is listed at ₹499 for 30 shared days, but the exact device limits across the three included apps require clarification.
* **International availability and multi-currency billing:** While pricing is heavily focused on Indian rupees (UPI/card), mention is made of a secondary payment processor when primary gateways fail; pricing outside India should be confirmed.
* **Current status of Naukri Neo:** The comparison notes Naukri Neo's pricing could not be loaded during the review; the product status and positioning against Naukri360 Pro should be periodically re-verified.
