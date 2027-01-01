



<p align="center">
  <a href="https://mj-portfolio-27.netlify.app/"><img src="./banner_light.jpg" alt="Banner image"></a>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/mjaroszewski/"><img src="./linkedin_pill.jpg" alt="LinkedIn" height="38"></a>
  <img src="data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='12' height='1'/>" alt="">
  <a href="https://mj-portfolio-27.netlify.app/"><img src="./website_pill.jpg" alt="Website" height="38"></a>
  <img src="data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='12' height='1'/>" alt="">
  <a href="https://mjaroszewski.site/Maciej_Jaroszewski.pdf"><img src="./cv_pill.jpg" alt="CV" height="38"></a>
  <img src="data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='12' height='1'/>" alt="">
  <a href="mailto:mjaropraca@gmail.com"><img src="./email_pill.jpg" alt="Email" height="38"></a>
</p>

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 340" width="850" height="340">
  <defs>
    <!-- Cień kart bazujący na rgba(33, 50, 94, 0.08) z Twojej palety -->
    <filter id="cardShadow" x="-5%" y="-10%" width="110%" height="130%">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#21325E" flood-opacity="0.08" />
    </filter>
  </defs>

  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&amp;display=swap');
    text {
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    }
    .header-title {
      font-size: 20px;
      font-weight: 800;
      fill: #16213C;
      letter-spacing: -0.02em;
    }
    .header-meta {
      font-size: 11px;
      font-weight: 500;
      fill: #8B91A1;
    }
    .stat-number {
      font-size: 28px;
      font-weight: 800;
      fill: #16213C;
      letter-spacing: -0.02em;
    }
    .stat-label {
      font-size: 12px;
      font-weight: 600;
      fill: #5C6373;
    }
    .stat-sub {
      font-size: 10px;
      font-weight: 500;
      fill: #8B91A1;
    }
    .bottom-number {
      font-size: 20px;
      font-weight: 800;
      fill: #16213C;
    }
    .bottom-label {
      font-size: 13px;
      font-weight: 500;
      fill: #5C6373;
    }
    .lang-text {
      font-size: 13px;
      font-weight: 600;
      fill: #21325E;
    }
  </style>

  <!-- Główny kontener sekcji (odpowiednik ramki Zazy w Twoim stylu) -->
  <rect x="2" y="2" width="846" height="336" rx="20" fill="#F6F7FA" stroke="#E6E8EE" stroke-width="1.5" />

  <!-- Górna belka: Tytuł i znacznik aktualizacji -->
  <g transform="translate(24, 38)">
    <text x="0" y="0" class="header-title">On GitHub</text>
    
    <!-- Pigułka informacyjna w stylu "Online · RAG" -->
    <g transform="translate(560, -18)">
      <rect width="242" height="26" rx="13" fill="#ECFDF3" stroke="#A9F0C6" stroke-width="1" />
      <circle cx="14" cy="13" r="3.5" fill="#2ECC71" />
      <text x="26" y="17" style="font-size: 10.5px; font-weight: 600; fill: #12784A;">redrawn nightly · {{UPDATE_DATE}}</text>
    </g>
  </g>

  <!-- ================= RZĄD 1: GŁÓWNE 4 KAFELKI METRYK ================= -->

  <!-- Kafelek 1: Contributions in the last year -->
  <g transform="translate(24, 58)" filter="url(#cardShadow)">
    <rect width="188" height="130" rx="14" fill="#FFFFFF" stroke="#E6E8EE" stroke-width="1.2" />
    <!-- Ikona kalendarza / wkładu -->
    <g transform="translate(150, 16)" fill="none" stroke="#21325E" stroke-width="1.6" stroke-linecap="round">
      <rect x="0" y="2" width="16" height="14" rx="3" stroke-width="1.5" />
      <line x1="4" y1="0" x2="4" y2="4" />
      <line x1="12" y1="0" x2="12" y2="4" />
      <line x1="0" y1="7" x2="16" y2="7" stroke-width="1.2" />
    </g>
    <text x="18" y="55" class="stat-number">{{CONTRIBUTIONS_YEAR}}</text>
    <text x="18" y="85" class="stat-label">contributions in</text>
    <text x="18" y="101" class="stat-label">the last year</text>
  </g>

  <!-- Kafelek 2: Current streak -->
  <g transform="translate(226, 58)" filter="url(#cardShadow)">
    <rect width="188" height="130" rx="14" fill="#FFFFFF" stroke="#E6E8EE" stroke-width="1.2" />
    <!-- Ikona ognia / płomienia (zielona z palety) -->
    <g transform="translate(152, 16)" fill="none" stroke="#2ECC71" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
      <path d="M7 0C7 3 2 4.5 2 8a6 6 0 0 0 12 0c0-4.5-4-6-4-8-1 2-2 3-3 3s-1-1 0-3z" />
    </g>
    <text x="18" y="55" class="stat-number">{{CURRENT_STREAK}}</text>
    <text x="18" y="85" class="stat-label">current streak</text>
    <text x="18" y="101" class="stat-sub">{{CURRENT_STREAK_SUB}}</text>
  </g>

  <!-- Kafelek 3: Longest streak ever -->
  <g transform="translate(428, 58)" filter="url(#cardShadow)">
    <rect width="188" height="130" rx="14" fill="#FFFFFF" stroke="#E6E8EE" stroke-width="1.2" />
    <!-- Ikona pucharu (bursztynowa z palety) -->
    <g transform="translate(150, 16)" fill="none" stroke="#E0A526" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
      <path d="M3 2h10v5a5 5 0 0 1-10 0V2z" />
      <path d="M1 4h2M13 4h2M8 11v4M5 15h6" />
    </g>
    <text x="18" y="55" class="stat-number">{{LONGEST_STREAK}}</text>
    <text x="18" y="85" class="stat-label">longest streak</text>
    <text x="18" y="101" class="stat-sub">ever achieved</text>
  </g>

  <!-- Kafelek 4: Contributions since start -->
  <g transform="translate(630, 58)" filter="url(#cardShadow)">
    <rect width="196" height="130" rx="14" fill="#FFFFFF" stroke="#E6E8EE" stroke-width="1.2" />
    <!-- Ikona wykresu słupkowego -->
    <g transform="translate(158, 16)" fill="none" stroke="#21325E" stroke-width="1.6" stroke-linecap="round">
      <line x1="3" y1="14" x2="3" y2="8" />
      <line x1="8" y1="14" x2="8" y2="3" />
      <line x1="13" y1="14" x2="13" y2="6" />
    </g>
    <text x="18" y="55" class="stat-number">{{CONTRIBUTIONS_ALL_TIME}}</text>
    <text x="18" y="85" class="stat-label">contributions</text>
    <text x="18" y="101" class="stat-sub">since {{SINCE_YEAR}}</text>
  </g>

  <!-- ================= RZĄD 2: DOLNE PANELE (REPOZYTORIA I JĘZYKI) ================= -->

  <!-- Panel dolny lewy: Publiczne repozytoria -->
  <g transform="translate(24, 206)" filter="url(#cardShadow)">
    <rect width="320" height="96" rx="14" fill="#FFFFFF" stroke="#E6E8EE" stroke-width="1.2" />
    <!-- Ikona folderu -->
    <g transform="translate(22, 36)" fill="none" stroke="#21325E" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
      <path d="M2 5a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5z" />
    </g>
    <text x="56" y="55" class="bottom-number">{{PUBLIC_REPOS}}</text>
    <text x="100" y="54" class="bottom-label">public repositories</text>
  </g>

  <!-- Panel dolny prawy: Najczęściej używane języki -->
  <g transform="translate(360, 206)" filter="url(#cardShadow)">
    <rect width="466" height="96" rx="14" fill="#FFFFFF" stroke="#E6E8EE" stroke-width="1.2" />
    <!-- Ikona kodu < / > -->
    <g transform="translate(22, 36)" fill="none" stroke="#21325E" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
      <polyline points="7 4 2 9 7 14" />
      <polyline points="13 4 18 9 13 14" />
    </g>
    <text x="54" y="42" class="bottom-label">Top Languages:</text>
    <text x="54" y="68" class="lang-text">{{TOP_LANGUAGES}}</text>
  </g>
</svg>


