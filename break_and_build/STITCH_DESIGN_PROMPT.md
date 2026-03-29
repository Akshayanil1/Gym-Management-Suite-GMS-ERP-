1. Brand: Break & Build — a premium modern gym.
Style: Dark mode, cinematic, luxury fitness brand aesthetic.
Fonts: Outfit (headings, bold), Inter (body text).
Color palette: Background #0A0A0F (deep dark), Cards #111118, Cards Hover #1A1A24, Elevated #16161F, Surface #1E1E2A, Text Primary #F5F5F7, Text Secondary #A1A1AA, Text Muted #71717A, Primary Orange #FF6B2C, Secondary Purple #7C3AED, Accent Green #06D6A0, Danger Red #FF4757.
Gradient: Orange-to-purple linear gradient used on hero text, CTA buttons, and featured badges.
Shadows: Deep black drop shadows on cards, orange glow on hover for primary elements.
Border radius: 12px for cards, 24px for pricing cards, full pill for buttons.
Style notes: Glassmorphism navbar with blur backdrop, smooth hover transitions (cards lift 4px), staggered fade-in animations on scroll. The website is a multi-page scrollable site with fixed top navigation.

Design a premium dark-mode gym website homepage for a gym called "Break & Build" with the tagline "Transform Your Body. Transform Your Life." The website must be a multi-section scrollable page, NOT a poster or single flat design.

TOP NAVIGATION BAR (fixed, glassmorphism with blur background):
Left: Orange-to-purple gradient square icon with dumbbell symbol + brand name "Break & Build" in bold white Outfit font.
Center: Navigation links — Home (active, white text), Plans, Classes, Trainers, About, Contact (muted gray text).
Right: "Login" button with orange-to-purple gradient background, pill shape.

SECTION 1 — HERO (full viewport height, dark background with subtle orange glow at top and purple glow at bottom-right):
Small pill badge at top: "🔥 Now Open — Join Today" with orange text on dark orange-tinted background with orange border.
Large headline: "Transform Your Body." in bold white Outfit font (72px). Below it: "Transform Your Life." with orange-to-purple gradient text.
Subtitle below: "State-of-the-art equipment, expert trainers, and a community that pushes you to break limits — all in one place." in muted gray text (18px).
Two buttons side by side: "View Plans →" (orange-to-purple gradient, white text, pill shape, orange glow shadow) and "Contact Us" (transparent with white border, pill shape).

SECTION 2 — STATS (dark background, vertical padding):
Four stats in a horizontal row, centered:
"500+" / "Active Members"
"15+" / "Expert Trainers"
"20+" / "Weekly Classes"
"98%" / "Satisfaction Rate"
Numbers are large (45px) with orange-to-purple gradient text. Labels are small muted gray.

SECTION 3 — FEATURES (dark background):
Small orange uppercase overline: "Why Choose Us"
Large heading: "Everything You Need to Crush Your Goals" in white Outfit bold.
Subtitle: "From world-class equipment to AI-powered insights, we've built the ultimate fitness ecosystem."
Six feature cards in a 3-column grid:
Card 1: 🏋️ icon, "Premium Equipment", "State-of-the-art machines, free weights, and functional training zones designed for every fitness level."
Card 2: 👨‍🏫 icon, "Certified Trainers", "Our nationally certified trainers create personalized programs and guide you every step of the way."
Card 3: 📱 icon, "Smart Check-in", "Biometric access, QR codes, or tap your phone — check in your way with our intelligent access system."
Card 4: 📊 icon, "Progress Tracking", "Track your body measurements, workout frequency, and fitness journey through your personal dashboard."
Card 5: 🧘 icon, "Group Classes", "From Yoga and HIIT to CrossFit and Zumba — find the perfect class to match your energy."
Card 6: 💰 icon, "Flexible Plans", "Monthly, quarterly, or annual — pick the plan that fits your budget. UPI payments accepted."
Each card: dark card background (#111118), subtle border, rounded 16px corners, icon in an orange-tinted square, card lifts on hover.

SECTION 4 — PRICING PREVIEW (slightly lighter background #111118):
Small orange overline: "Membership"
Heading: "Plans That Fit Your Ambition"
Subtitle: "Start your fitness journey with zero commitment. Upgrade anytime."
Three pricing cards side by side:
Card 1 (left): "Basic Plan" name, "₹999" large price "/monthly", features list with ✅ and ❌ marks: "Gym Access ✅", "Locker Room ✅", "Group Classes ❌", "Personal Training ❌", "WhatsApp Updates ❌". "Get Started" outline button.
Card 2 (center, highlighted — orange border, orange glow, "Most Popular" badge pill on top): "Pro Plan", "₹2,499" "/monthly", "Gym Access ✅", "Locker Room ✅", "Group Classes ✅", "Personal Training ❌", "WhatsApp Updates ✅". "Get Started" gradient button.
Card 3 (right): "Platinum Plan", "₹4,999" "/monthly", "Gym Access ✅", "Locker Room ✅", "Group Classes ✅", "Personal Training ✅", "WhatsApp Updates ✅". "Get Started" outline button.
Below cards: "View All Plans →" centered link.

SECTION 5 — CTA (dark background):
Large heading: "Ready to Start Your Transformation?"
Subtitle: "Join hundreds of members who've already changed their lives. Your journey begins with one step."
"Join Now →" large gradient pill button, centered.

BOTTOM — FOOTER (dark card background #111118, border top):
4-column layout:
Column 1: "🏋️ Break & Build" brand, "Transform your body. Transform your life. The most advanced gym management experience, built for modern fitness facilities."
Column 2: "Quick Links" heading with links: Membership Plans, Class Schedule, Our Trainers, Contact Us.
Column 3: "Members" heading with links: Member Login, My Dashboard, Check-in History, Payments.
Column 4: "Contact" heading with: 📍 Your City, India / 📞 +91 98765 43210 / 📧 hello@breakandbuild.com / 🕐 5 AM – 11 PM Daily.
Bottom bar: "© 2026 Break & Build. Powered by Break & Build ERP." on the left, social icons (Instagram, Facebook, YouTube, Twitter) as small dark squares on the right.

Make this a fully scrollable multi-section website page, not a single poster. Every section should scroll naturally.

<!DOCTYPE html>

<html class="dark" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>BREAK &amp; BUILD | THE OBSIDIAN ARENA</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;700;900&amp;family=Inter:wght@300;400;600;700&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<script id="tailwind-config">
      tailwind.config = {
        darkMode: "class",
        theme: {
          extend: {
            colors: {
              "surface-container-highest": "#35343a",
              "on-secondary-fixed-variant": "#5a00c6",
              "on-primary-fixed-variant": "#802900",
              "tertiary-fixed": "#54fdc4",
              "surface-variant": "#35343a",
              "secondary-fixed": "#eaddff",
              "primary": "#ffb59a",
              "on-secondary-fixed": "#25005a",
              "error": "#ffb4ab",
              "surface-container-low": "#1b1b20",
              "tertiary": "#27e0a9",
              "outline": "#a98a7f",
              "secondary": "#d2bbff",
              "on-tertiary-fixed": "#002116",
              "secondary-fixed-dim": "#d2bbff",
              "primary-fixed-dim": "#ffb59a",
              "primary-fixed": "#ffdbcf",
              "on-surface-variant": "#e2bfb3",
              "background": "#0a0a0f",
              "outline-variant": "#594139",
              "on-error-container": "#ffdad6",
              "tertiary-container": "#00ae81",
              "on-secondary-container": "#c9aeff",
              "on-error": "#690005",
              "on-secondary": "#3f008e",
              "secondary-container": "#6001d1",
              "on-tertiary-container": "#003928",
              "on-background": "#e4e1e9",
              "inverse-surface": "#e4e1e9",
              "on-primary-container": "#5c1c00",
              "tertiary-fixed-dim": "#27e0a9",
              "surface-container": "#1f1f25",
              "surface-bright": "#39383e",
              "on-tertiary-fixed-variant": "#00513b",
              "surface-tint": "#ffb59a",
              "surface": "#131318",
              "surface-container-high": "#2a292f",
              "on-tertiary": "#003827",
              "error-container": "#93000a",
              "on-primary-fixed": "#380d00",
              "surface-container-lowest": "#0e0e13",
              "primary-container": "#ff6b2c",
              "on-primary": "#5b1b00",
              "inverse-on-surface": "#303036",
              "on-surface": "#e4e1e9",
              "inverse-primary": "#a83900",
              "surface-dim": "#131318"
            },
            fontFamily: {
              "headline": ["Lexend", "sans-serif"],
              "body": ["Inter", "sans-serif"],
              "label": ["Inter", "sans-serif"]
            },
            borderRadius: {"DEFAULT": "0.125rem", "lg": "0.25rem", "xl": "0.5rem", "full": "0.75rem"},
          },
        },
      }
    </script>
<style>
        .material-symbols-outlined {
            font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
        }
        .text-gradient {
            background: linear-gradient(135deg, #FF6B2C 0%, #7C3AED 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .bg-gradient-main {
            background: linear-gradient(135deg, #FF6B2C 0%, #7C3AED 100%);
        }
        .glow-primary {
            box-shadow: 0 0 24px rgba(255, 107, 44, 0.2);
        }
        .hero-glow-top {
            background: radial-gradient(circle at top, rgba(255, 107, 44, 0.15) 0%, transparent 50%);
        }
        .hero-glow-bottom {
            background: radial-gradient(circle at bottom right, rgba(124, 58, 237, 0.15) 0%, transparent 50%);
        }
    </style>
<style>
    body {
      min-height: max(884px, 100dvh);
    }
  </style>
  </head>
<body class="bg-background text-on-background font-body selection:bg-primary/30">
<!-- TopAppBar -->
<header class="fixed top-0 w-full z-50 bg-[#1b1b20]/60 backdrop-blur-xl shadow-[0_0_24px_rgba(255,107,44,0.04)]">
<div class="flex justify-between items-center px-8 py-4 max-w-full mx-auto">
<div class="flex items-center gap-3">
<span class="material-symbols-outlined text-[#ffb59a] text-3xl" data-icon="fitness_center">fitness_center</span>
<span class="text-2xl font-black tracking-tighter text-[#ffb59a] italic font-headline uppercase">BREAK &amp; BUILD</span>
</div>
<nav class="hidden md:flex items-center gap-8 font-inter text-sm tracking-widest uppercase">
<a class="text-[#ffb59a] border-b-2 border-[#ffb59a] pb-1" href="#">Programs</a>
<a class="text-[#e4e1e9] hover:text-[#ffb59a] transition-colors" href="#">Elite Trainers</a>
<a class="text-[#e4e1e9] hover:text-[#ffb59a] transition-colors" href="#">The Arena</a>
<a class="text-[#e4e1e9] hover:text-[#ffb59a] transition-colors" href="#">Recovery</a>
</nav>
<button class="bg-primary-container text-on-primary-fixed px-6 py-2 rounded-full font-headline font-bold text-sm tracking-widest uppercase hover:scale-95 transition-all duration-200 glow-primary">
                LOGIN
            </button>
</div>
</header>
<main>
<!-- Section 1: Hero -->
<section class="relative min-h-screen flex flex-col items-center justify-center px-6 pt-20 overflow-hidden">
<div class="absolute inset-0 hero-glow-top"></div>
<div class="absolute inset-0 hero-glow-bottom"></div>
<div class="relative z-10 text-center max-w-4xl mx-auto">
<div class="inline-flex items-center gap-2 px-4 py-1 rounded-full border border-primary/30 bg-primary/10 mb-8">
<span class="material-symbols-outlined text-primary text-sm" data-icon="local_fire_department" style="font-variation-settings: 'FILL' 1;">local_fire_department</span>
<span class="text-primary font-headline font-bold text-xs tracking-widest uppercase">Now Open — Join Today</span>
</div>
<h1 class="font-headline font-black text-5xl md:text-8xl tracking-tighter uppercase leading-[0.9] mb-4">
                    Transform <br class="md:hidden"/>Your Body.
                    <span class="block text-gradient mt-2">Transform Your Life.</span>
</h1>
<p class="text-on-surface-variant text-lg md:text-xl max-w-2xl mx-auto mb-12 font-light leading-relaxed">
                    State-of-the-art equipment, expert trainers, and a community that pushes you to break limits — all in one place.
                </p>
<div class="flex flex-col md:flex-row items-center justify-center gap-6">
<a class="w-full md:w-auto px-10 py-5 bg-gradient-main text-white font-headline font-black rounded-full text-lg uppercase tracking-widest flex items-center justify-center gap-2 hover:scale-105 transition-transform glow-primary" href="#pricing">
                        View Plans <span class="material-symbols-outlined" data-icon="arrow_forward">arrow_forward</span>
</a>
<a class="w-full md:w-auto px-10 py-5 border-2 border-on-surface/20 text-on-surface font-headline font-black rounded-full text-lg uppercase tracking-widest hover:bg-on-surface/5 transition-colors" href="#">
                        Contact Us
                    </a>
</div>
</div>
<!-- Hero Image Cutout -->
<div class="relative w-full max-w-6xl mt-16 group">
<img alt="Gym Interior" class="w-full h-[400px] md:h-[600px] object-cover rounded-3xl opacity-40 grayscale group-hover:grayscale-0 transition-all duration-700" data-alt="Cinematic wide shot of a luxury gym interior with dark obsidian walls, orange neon accents, and high-end weight lifting machines" src="https://lh3.googleusercontent.com/aida-public/AB6AXuA4qGLsJPVdvadjiKAyv4yRAOR5tkWruZ6eDbg0NckUiteJkTh6UFbGOGKbnPDHWs6bz052-gv_pTrBICyUoO3-JKhcdzsLYcbVFJQ-E-V5xYIKohm17NMJIGdDjk-DsQ_K6CnvOBDINE39nJQ3ZMsUZR91HWxmsi_PTF8t0T8pA5_v6APih-H07KeqTDzb6GiXxepDYBSeAQXm9aeKVcR2iepDp6f0mBD_mEMTEsY9-loYE6oP8ChQSLVpCx-LK-P-wMzSFSWEC8E"/>
<div class="absolute inset-0 bg-gradient-to-t from-background via-transparent to-transparent"></div>
</div>
</section>
<!-- Section 2: Stats -->
<section class="py-20 px-6 border-y border-outline-variant/15">
<div class="max-w-7xl mx-auto">
<div class="grid grid-cols-2 md:grid-cols-4 gap-12 text-center">
<div class="space-y-2">
<div class="text-4xl md:text-6xl font-headline font-black text-gradient">500+</div>
<div class="text-on-surface-variant font-label text-xs uppercase tracking-[0.2em]">Active Members</div>
</div>
<div class="space-y-2">
<div class="text-4xl md:text-6xl font-headline font-black text-gradient">15+</div>
<div class="text-on-surface-variant font-label text-xs uppercase tracking-[0.2em]">Expert Trainers</div>
</div>
<div class="space-y-2">
<div class="text-4xl md:text-6xl font-headline font-black text-gradient">20+</div>
<div class="text-on-surface-variant font-label text-xs uppercase tracking-[0.2em]">Weekly Classes</div>
</div>
<div class="space-y-2">
<div class="text-4xl md:text-6xl font-headline font-black text-gradient">98%</div>
<div class="text-on-surface-variant font-label text-xs uppercase tracking-[0.2em]">Satisfaction Rate</div>
</div>
</div>
</div>
</section>
<!-- Section 3: Features -->
<section class="py-32 px-6">
<div class="max-w-7xl mx-auto">
<div class="text-center mb-20 space-y-4">
<span class="text-primary font-headline font-bold text-sm tracking-[0.3em] uppercase">Why Choose Us</span>
<h2 class="text-4xl md:text-6xl font-headline font-black uppercase tracking-tighter">Everything You Need <br/>to Crush Your Goals</h2>
<p class="text-on-surface-variant max-w-2xl mx-auto">From world-class equipment to AI-powered insights, we've built the ultimate fitness ecosystem.</p>
</div>
<div class="grid grid-cols-1 md:grid-cols-3 gap-8">
<!-- Feature Card 1 -->
<div class="p-8 rounded-[2rem] bg-surface-container-low border border-outline-variant/10 group hover:border-primary/30 transition-all duration-300">
<div class="w-16 h-16 bg-primary/10 flex items-center justify-center rounded-2xl mb-8 group-hover:scale-110 transition-transform">
<span class="material-symbols-outlined text-primary text-3xl" data-icon="fitness_center">fitness_center</span>
</div>
<h3 class="text-2xl font-headline font-black mb-4 uppercase">Premium Equipment</h3>
<p class="text-on-surface-variant leading-relaxed">State-of-the-art machines, free weights, and functional training zones designed for every fitness level.</p>
</div>
<!-- Feature Card 2 -->
<div class="p-8 rounded-[2rem] bg-surface-container-low border border-outline-variant/10 group hover:border-primary/30 transition-all duration-300">
<div class="w-16 h-16 bg-primary/10 flex items-center justify-center rounded-2xl mb-8 group-hover:scale-110 transition-transform">
<span class="material-symbols-outlined text-primary text-3xl" data-icon="supervisor_account">supervisor_account</span>
</div>
<h3 class="text-2xl font-headline font-black mb-4 uppercase">Certified Trainers</h3>
<p class="text-on-surface-variant leading-relaxed">Our nationally certified trainers create personalized programs and guide you every step of the way.</p>
</div>
<!-- Feature Card 3 -->
<div class="p-8 rounded-[2rem] bg-surface-container-low border border-outline-variant/10 group hover:border-primary/30 transition-all duration-300">
<div class="w-16 h-16 bg-primary/10 flex items-center justify-center rounded-2xl mb-8 group-hover:scale-110 transition-transform">
<span class="material-symbols-outlined text-primary text-3xl" data-icon="qr_code_scanner">qr_code_scanner</span>
</div>
<h3 class="text-2xl font-headline font-black mb-4 uppercase">Smart Check-in</h3>
<p class="text-on-surface-variant leading-relaxed">Biometric access, QR codes, or tap your phone — check in your way with our intelligent access system.</p>
</div>
<!-- Feature Card 4 -->
<div class="p-8 rounded-[2rem] bg-surface-container-low border border-outline-variant/10 group hover:border-primary/30 transition-all duration-300">
<div class="w-16 h-16 bg-primary/10 flex items-center justify-center rounded-2xl mb-8 group-hover:scale-110 transition-transform">
<span class="material-symbols-outlined text-primary text-3xl" data-icon="monitoring">monitoring</span>
</div>
<h3 class="text-2xl font-headline font-black mb-4 uppercase">Progress Tracking</h3>
<p class="text-on-surface-variant leading-relaxed">Track your body measurements, workout frequency, and fitness journey through your personal dashboard.</p>
</div>
<!-- Feature Card 5 -->
<div class="p-8 rounded-[2rem] bg-surface-container-low border border-outline-variant/10 group hover:border-primary/30 transition-all duration-300">
<div class="w-16 h-16 bg-primary/10 flex items-center justify-center rounded-2xl mb-8 group-hover:scale-110 transition-transform">
<span class="material-symbols-outlined text-primary text-3xl" data-icon="groups">groups</span>
</div>
<h3 class="text-2xl font-headline font-black mb-4 uppercase">Group Classes</h3>
<p class="text-on-surface-variant leading-relaxed">From Yoga and HIIT to CrossFit and Zumba — find the perfect class to match your energy.</p>
</div>
<!-- Feature Card 6 -->
<div class="p-8 rounded-[2rem] bg-surface-container-low border border-outline-variant/10 group hover:border-primary/30 transition-all duration-300">
<div class="w-16 h-16 bg-primary/10 flex items-center justify-center rounded-2xl mb-8 group-hover:scale-110 transition-transform">
<span class="material-symbols-outlined text-primary text-3xl" data-icon="account_balance_wallet">account_balance_wallet</span>
</div>
<h3 class="text-2xl font-headline font-black mb-4 uppercase">Flexible Plans</h3>
<p class="text-on-surface-variant leading-relaxed">Monthly, quarterly, or annual — pick the plan that fits your budget. UPI payments accepted.</p>
</div>
</div>
</div>
</section>
<!-- Section 4: Pricing -->
<section class="py-32 px-6 bg-surface-container-lowest" id="pricing">
<div class="max-w-7xl mx-auto">
<div class="text-center mb-20 space-y-4">
<span class="text-primary font-headline font-bold text-sm tracking-[0.3em] uppercase">Membership</span>
<h2 class="text-4xl md:text-6xl font-headline font-black uppercase tracking-tighter">Plans That Fit Your Ambition</h2>
</div>
<div class="grid grid-cols-1 lg:grid-cols-3 gap-8 items-stretch">
<!-- Basic -->
<div class="p-10 rounded-[2.5rem] bg-background border border-outline-variant/10 flex flex-col">
<div class="mb-8">
<h4 class="text-on-surface-variant font-headline font-bold text-xs uppercase tracking-widest mb-4">Basic</h4>
<div class="flex items-baseline gap-1">
<span class="text-4xl font-headline font-black">₹999</span>
<span class="text-on-surface-variant text-sm">/mo</span>
</div>
</div>
<ul class="space-y-4 mb-10 flex-grow">
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-tertiary text-xl" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
<span class="text-on-surface">Gym Access</span>
</li>
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-tertiary text-xl" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
<span class="text-on-surface">Locker Room</span>
</li>
<li class="flex items-center gap-3 opacity-30">
<span class="material-symbols-outlined text-error text-xl" data-icon="cancel" style="font-variation-settings: 'FILL' 1;">cancel</span>
<span class="text-on-surface">Personal Trainer</span>
</li>
<li class="flex items-center gap-3 opacity-30">
<span class="material-symbols-outlined text-error text-xl" data-icon="cancel" style="font-variation-settings: 'FILL' 1;">cancel</span>
<span class="text-on-surface">AI Insights</span>
</li>
</ul>
<button class="w-full py-4 border-2 border-outline-variant hover:border-primary transition-colors rounded-full font-headline font-black uppercase tracking-widest">Select Basic</button>
</div>
<!-- Pro -->
<div class="p-10 rounded-[2.5rem] bg-surface-container-low border-2 border-primary glow-primary flex flex-col relative scale-105 z-10">
<div class="absolute -top-4 left-1/2 -translate-x-1/2 px-6 py-1 bg-primary text-on-primary-fixed rounded-full font-headline font-bold text-xs uppercase tracking-widest shadow-xl">Most Popular</div>
<div class="mb-8">
<h4 class="text-primary font-headline font-bold text-xs uppercase tracking-widest mb-4">Pro</h4>
<div class="flex items-baseline gap-1">
<span class="text-6xl font-headline font-black text-gradient">₹2,499</span>
<span class="text-on-surface-variant text-sm">/mo</span>
</div>
</div>
<ul class="space-y-4 mb-10 flex-grow">
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-tertiary text-xl" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
<span class="text-on-surface">All Gym Access</span>
</li>
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-tertiary text-xl" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
<span class="text-on-surface">Premium Lockers</span>
</li>
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-tertiary text-xl" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
<span class="text-on-surface">Group Classes Inc.</span>
</li>
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-tertiary text-xl" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
<span class="text-on-surface">Dashboard Tracking</span>
</li>
<li class="flex items-center gap-3 opacity-30">
<span class="material-symbols-outlined text-error text-xl" data-icon="cancel" style="font-variation-settings: 'FILL' 1;">cancel</span>
<span class="text-on-surface">Private PT Sessions</span>
</li>
</ul>
<button class="w-full py-5 bg-gradient-main text-white rounded-full font-headline font-black uppercase tracking-widest shadow-lg shadow-primary/20">Go Pro Now</button>
</div>
<!-- Platinum -->
<div class="p-10 rounded-[2.5rem] bg-background border border-outline-variant/10 flex flex-col">
<div class="mb-8">
<h4 class="text-on-surface-variant font-headline font-bold text-xs uppercase tracking-widest mb-4">Platinum</h4>
<div class="flex items-baseline gap-1">
<span class="text-4xl font-headline font-black">₹4,999</span>
<span class="text-on-surface-variant text-sm">/mo</span>
</div>
</div>
<ul class="space-y-4 mb-10 flex-grow">
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-tertiary text-xl" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
<span class="text-on-surface">All Features Included</span>
</li>
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-tertiary text-xl" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
<span class="text-on-surface">24/7 Priority Access</span>
</li>
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-tertiary text-xl" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
<span class="text-on-surface">2x PT Sessions/week</span>
</li>
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-tertiary text-xl" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
<span class="text-on-surface">Recovery Lounge</span>
</li>
</ul>
<button class="w-full py-4 border-2 border-outline-variant hover:border-primary transition-colors rounded-full font-headline font-black uppercase tracking-widest">Select Platinum</button>
</div>
</div>
<div class="mt-16 text-center">
<a class="inline-flex items-center gap-2 text-primary font-headline font-bold uppercase tracking-widest hover:gap-4 transition-all" href="#">
                        View All Plans <span class="material-symbols-outlined" data-icon="arrow_forward">arrow_forward</span>
</a>
</div>
</div>
</section>
<!-- Section 5: CTA -->
<section class="py-32 px-6">
<div class="max-w-5xl mx-auto rounded-[3rem] bg-surface-container-high border border-primary/20 p-12 md:p-24 text-center overflow-hidden relative">
<div class="absolute top-0 right-0 w-64 h-64 bg-primary/20 blur-[100px] -mr-32 -mt-32"></div>
<div class="absolute bottom-0 left-0 w-64 h-64 bg-secondary/20 blur-[100px] -ml-32 -mb-32"></div>
<div class="relative z-10 space-y-8">
<h2 class="text-4xl md:text-7xl font-headline font-black uppercase tracking-tighter leading-none">Ready to Start <br/>Your Transformation?</h2>
<p class="text-on-surface-variant text-xl max-w-xl mx-auto">Join hundreds of members who've already changed their lives.</p>
<button class="px-16 py-6 bg-gradient-main text-white font-headline font-black rounded-full text-xl uppercase tracking-widest hover:scale-105 transition-transform glow-primary inline-flex items-center gap-3">
                        Join Now <span class="material-symbols-outlined" data-icon="arrow_forward">arrow_forward</span>
</button>
</div>
</div>
</section>
</main>
<!-- Footer -->
<footer class="bg-[#0e0e13] w-full pt-20 pb-10 border-t border-[#35343a]/15">
<div class="grid grid-cols-1 md:grid-cols-4 gap-12 px-12 max-w-7xl mx-auto">
<div class="space-y-6">
<div class="flex items-center gap-3">
<span class="material-symbols-outlined text-[#ffb59a] text-2xl" data-icon="fitness_center">fitness_center</span>
<span class="font-lexend font-black text-[#ffb59a] text-xl tracking-tighter uppercase italic">BREAK &amp; BUILD</span>
</div>
<p class="text-[#e4e1e9]/60 text-sm leading-relaxed">Defining the next generation of elite athletic training. Join the revolution in the Obsidian Arena.</p>
</div>
<div class="space-y-4">
<h5 class="font-headline font-bold text-on-surface text-sm uppercase tracking-widest">Experience</h5>
<ul class="space-y-2 font-inter text-sm tracking-widest uppercase">
<li><a class="text-[#e4e1e9]/60 hover:text-[#ffb59a] transition-colors" href="#">Programs</a></li>
<li><a class="text-[#e4e1e9]/60 hover:text-[#ffb59a] transition-colors" href="#">Elite Trainers</a></li>
<li><a class="text-[#e4e1e9]/60 hover:text-[#ffb59a] transition-colors" href="#">The Arena</a></li>
</ul>
</div>
<div class="space-y-4">
<h5 class="font-headline font-bold text-on-surface text-sm uppercase tracking-widest">Community</h5>
<ul class="space-y-2 font-inter text-sm tracking-widest uppercase">
<li><a class="text-[#e4e1e9]/60 hover:text-[#ffb59a] transition-colors" href="#">Recovery</a></li>
<li><a class="text-[#e4e1e9]/60 hover:text-[#ffb59a] transition-colors" href="#">Privacy Policy</a></li>
<li><a class="text-[#e4e1e9]/60 hover:text-[#ffb59a] transition-colors" href="#">Terms of Service</a></li>
</ul>
</div>
<div class="space-y-4">
<h5 class="font-headline font-bold text-on-surface text-sm uppercase tracking-widest">Connect</h5>
<div class="flex gap-4">
<a class="w-10 h-10 rounded-full border border-outline-variant/30 flex items-center justify-center hover:bg-primary/10 hover:text-primary transition-all" href="#">
<span class="material-symbols-outlined text-sm" data-icon="share">share</span>
</a>
<a class="w-10 h-10 rounded-full border border-outline-variant/30 flex items-center justify-center hover:bg-primary/10 hover:text-primary transition-all" href="#">
<span class="material-symbols-outlined text-sm" data-icon="mail">mail</span>
</a>
</div>
<div class="text-[#e4e1e9]/40 text-xs tracking-widest mt-8">
                    © 2024 BREAK &amp; BUILD. THE OBSIDIAN ARENA.
                </div>
</div>
</div>
</footer>
</body></html>



2. Brand: Break & Build — a premium modern gym.
Style: Dark mode, cinematic, luxury fitness brand aesthetic.
Fonts: Outfit (headings, bold), Inter (body text).
Color palette: Background #0A0A0F (deep dark), Cards #111118, Cards Hover #1A1A24, Elevated #16161F, Surface #1E1E2A, Text Primary #F5F5F7, Text Secondary #A1A1AA, Text Muted #71717A, Primary Orange #FF6B2C, Secondary Purple #7C3AED, Accent Green #06D6A0, Danger Red #FF4757.
Gradient: Orange-to-purple linear gradient used on hero text, CTA buttons, and featured badges.
Shadows: Deep black drop shadows on cards, orange glow on hover for primary elements.
Border radius: 12px for cards, 24px for pricing cards, full pill for buttons.
Style notes: Glassmorphism navbar with blur backdrop, smooth hover transitions (cards lift 4px), staggered fade-in animations on scroll. The website is a multi-page scrollable site with fixed top navigation.

Design a premium dark-mode gym website MEMBERSHIP PLANS page for "Break & Build" gym. This is a multi-section scrollable website page, NOT a poster.

TOP NAVIGATION BAR (same as homepage):
Left: Brand icon + "Break & Build"
Center: Home, Plans (active, white), Classes, Trainers, About, Contact
Right: "Login" gradient pill button.

SECTION 1 — PAGE HEADER (dark background with subtle orange radial glow from top):
Large heading: "Choose Your Plan" with "Plan" in orange-to-purple gradient text.
Subtitle: "Find the perfect membership for your fitness journey. All plans include gym access, lockers, and showers."

SECTION 2 — PRICING CARDS (dark background, 3 cards in a row):

Card 1 — BASIC PLAN:
"Basic" in bold white Outfit heading.
"₹999" in large bold white Outfit (48px) with "/monthly" in muted gray beside it.
"30 days of access" in muted gray below price.
Feature checklist:
❌ Gym Access (included — use ✅)
✅ Locker Room
✅ Shower Facility
❌ Group Classes
❌ Personal Training
❌ WhatsApp Reminders
❌ UPI Payment Links
"Get Started" outlined button (white border, pill shape).

Card 2 — PRO PLAN (HIGHLIGHTED — has orange border, orange glow shadow, and gradient "Most Popular" pill badge at the top center):
"Pro" heading.
"₹2,499" large bold "/monthly"
"90 days of access"
Feature checklist:
✅ Gym Access
✅ Locker Room
✅ Shower Facility
✅ Group Classes (8 credits/month)
❌ Personal Training
✅ WhatsApp Reminders
✅ UPI Payment Links
"Get Started" orange-to-purple gradient button, pill shape.

Card 3 — PLATINUM PLAN:
"Platinum" heading.
"₹4,999" large "/monthly"
"365 days of access"
Feature checklist:
✅ Gym Access
✅ Locker Room
✅ Shower Facility
✅ Unlimited Group Classes
✅ 4 Personal Training sessions/month
✅ WhatsApp Reminders
✅ UPI Payment Links
"Get Started" outlined button.

SECTION 3 — FAQ (slightly lighter background #111118):
Heading: "Frequently Asked Questions"
5 accordion items (click to expand with smooth animation):
Q: "Can I freeze my membership?" A: "Yes! Depending on your plan, you can freeze your membership for a specified number of days. Check your plan details for the maximum freeze days allowed."
Q: "Is there a joining fee?" A: "No joining fees! The price you see is the price you pay. We believe in transparent pricing with no hidden charges."
Q: "Can I upgrade or downgrade my plan?" A: "Absolutely. You can switch plans at any time. If upgrading, you'll only pay the pro-rated difference. Downgrades take effect from the next billing cycle."
Q: "What payment methods are accepted?" A: "We accept UPI (GPay, PhonePe, Paytm), cash, card payments, and bank transfers. Renewal links are sent directly via WhatsApp for your convenience."
Q: "Do I get a personal trainer?" A: "Our Platinum plans include 1-on-1 personal training sessions. Gold members get group training sessions. All members can book individual sessions at an additional cost."
Each item has a divider line between them, chevron ▼ on the right.

BOTTOM — FOOTER (same as homepage):
4-column layout with brand, Quick Links, Members links, Contact info, copyright bar.

Make this a fully scrollable multi-section website page.

<!DOCTYPE html>

<html class="dark" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>Membership Plans | THE ARENA</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;700;900&amp;family=Inter:wght@300;400;600;700&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<script id="tailwind-config">
        tailwind.config = {
          darkMode: "class",
          theme: {
            extend: {
              colors: {
                "primary-fixed-dim": "#ffb59a",
                "background": "#131318",
                "on-tertiary-container": "#003928",
                "on-primary": "#5b1b00",
                "surface-container": "#1f1f25",
                "error": "#ffb4ab",
                "on-tertiary-fixed": "#002116",
                "error-container": "#93000a",
                "primary-fixed": "#ffdbcf",
                "on-error": "#690005",
                "surface-bright": "#39383e",
                "primary": "#ffb59a",
                "surface": "#131318",
                "tertiary-container": "#00ae81",
                "surface-dim": "#131318",
                "inverse-primary": "#a83900",
                "on-secondary": "#3f008e",
                "tertiary-fixed": "#54fdc4",
                "surface-tint": "#ffb59a",
                "surface-container-low": "#1b1b20",
                "surface-variant": "#35343a",
                "secondary": "#d2bbff",
                "inverse-surface": "#e4e1e9",
                "tertiary": "#27e0a9",
                "on-surface": "#e4e1e9",
                "on-secondary-container": "#c9aeff",
                "outline-variant": "#594139",
                "on-surface-variant": "#e2bfb3",
                "tertiary-fixed-dim": "#27e0a9",
                "on-primary-fixed": "#380d00",
                "on-primary-fixed-variant": "#802900",
                "secondary-fixed-dim": "#d2bbff",
                "on-secondary-fixed": "#25005a",
                "secondary-fixed": "#eaddff",
                "inverse-on-surface": "#303036",
                "surface-container-lowest": "#0e0e13",
                "primary-container": "#ff6b2c",
                "on-background": "#e4e1e9",
                "secondary-container": "#6001d1",
                "surface-container-high": "#2a292f",
                "on-error-container": "#ffdad6",
                "on-tertiary-fixed-variant": "#00513b",
                "on-primary-container": "#5c1c00",
                "outline": "#a98a7f",
                "on-secondary-fixed-variant": "#5a00c6",
                "surface-container-highest": "#35343a",
                "on-tertiary": "#003827"
              },
              fontFamily: {
                "headline": ["Lexend"],
                "body": ["Inter"],
                "label": ["Inter"]
              },
              borderRadius: {"DEFAULT": "0.125rem", "lg": "0.25rem", "xl": "0.5rem", "full": "0.75rem"},
            },
          },
        }
    </script>
<style>
        .material-symbols-outlined {
            font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
        }
        .glass-panel {
            background: rgba(42, 41, 47, 0.6);
            backdrop-filter: blur(12px);
        }
        .text-gradient {
            background: linear-gradient(to right, #ff6b2c, #6001d1);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .glow-orange {
            box-shadow: 0 0 24px rgba(255, 107, 44, 0.15);
        }
    </style>
<style>
    body {
      min-height: max(884px, 100dvh);
    }
  </style>
  </head>
<body class="bg-surface-container-lowest text-on-surface font-body selection:bg-primary-container selection:text-on-primary-container">
<!-- Top Navigation Bar -->
<header class="fixed top-0 w-full z-50 bg-surface-container-high/60 backdrop-blur-xl shadow-[0_0_24px_rgba(255,107,44,0.04)]">
<nav class="flex justify-between items-center px-8 h-20 max-w-screen-2xl mx-auto">
<div class="flex items-center gap-3">
<span class="material-symbols-outlined text-orange-500 text-3xl" data-icon="fitness_center">fitness_center</span>
<span class="text-2xl font-black italic tracking-tighter text-transparent bg-clip-text bg-gradient-to-r from-[#ff6b2c] to-[#6001d1] font-headline">THE ARENA</span>
</div>
<div class="hidden md:flex items-center space-x-8 font-label text-sm tracking-widest uppercase">
<a class="text-zinc-400 font-medium hover:text-zinc-100 transition-colors" href="#">Home</a>
<a class="text-orange-500 font-bold border-b-2 border-orange-500 pb-1" href="#">Programs</a>
<a class="text-zinc-400 font-medium hover:text-zinc-100 transition-colors" href="#">Trainers</a>
<a class="text-zinc-400 font-medium hover:text-zinc-100 transition-colors" href="#">Locations</a>
<a class="text-zinc-400 font-medium hover:text-zinc-100 transition-colors" href="#">Contact</a>
</div>
<div>
<button class="bg-gradient-to-r from-primary-container to-secondary-container text-on-primary-fixed px-8 py-2.5 rounded-xl font-bold tracking-tight active:scale-95 transition-transform">
                    Login
                </button>
</div>
</nav>
</header>
<main class="pt-32 pb-24 px-6 max-w-7xl mx-auto">
<!-- Section 1: Page Header -->
<section class="text-center mb-24">
<h1 class="font-headline font-black text-6xl md:text-8xl tracking-tighter uppercase mb-6 leading-none">
                Choose Your <span class="text-gradient">Plan</span>
</h1>
<p class="text-zinc-400 text-lg md:text-xl max-w-2xl mx-auto font-light leading-relaxed">
                Find the perfect membership for your fitness journey. All plans include full gym access, premium lockers, and recovery showers.
            </p>
</section>
<!-- Section 2: Pricing Cards -->
<section class="grid grid-cols-1 md:grid-cols-3 gap-8 items-end">
<!-- Basic Plan -->
<div class="bg-surface-container-low p-10 rounded-xl transition-all duration-300 hover:bg-surface-container-high group border border-transparent">
<div class="mb-8">
<span class="text-zinc-500 font-label text-xs tracking-[0.2em] uppercase font-bold">Standard</span>
<h3 class="text-3xl font-headline font-black mt-2">Basic</h3>
</div>
<div class="mb-10 flex items-baseline gap-1">
<span class="text-4xl font-black font-headline text-on-surface">₹999</span>
<span class="text-zinc-500 font-medium">/monthly</span>
</div>
<ul class="space-y-4 mb-12 text-zinc-300">
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-primary text-sm" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
                        30 days access
                    </li>
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-primary text-sm" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
                        Gym Floor Access
                    </li>
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-primary text-sm" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
                        Locker Room &amp; Showers
                    </li>
<li class="flex items-center gap-3 text-zinc-600">
<span class="material-symbols-outlined text-sm" data-icon="cancel">cancel</span>
                        Personal Trainer
                    </li>
</ul>
<button class="w-full py-4 border border-outline-variant text-on-surface font-bold rounded-xl hover:bg-on-surface hover:text-background transition-colors active:scale-95">
                    Choose Basic
                </button>
</div>
<!-- Pro Plan (Highlighted) -->
<div class="bg-surface-container-high p-10 rounded-xl border-2 border-primary-container relative glow-orange transform md:scale-105 z-10">
<div class="absolute -top-4 left-1/2 -translate-x-1/2 bg-gradient-to-r from-primary-container to-secondary-container px-6 py-1 rounded-full text-[10px] font-black tracking-widest uppercase text-on-primary-fixed">
                    Most Popular
                </div>
<div class="mb-8">
<span class="text-primary font-label text-xs tracking-[0.2em] uppercase font-bold">Performance</span>
<h3 class="text-4xl font-headline font-black mt-2">Pro</h3>
</div>
<div class="mb-10 flex items-baseline gap-1">
<span class="text-5xl font-black font-headline text-on-surface">₹2,499</span>
<span class="text-zinc-500 font-medium">/monthly</span>
</div>
<ul class="space-y-4 mb-12 text-on-surface">
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-primary" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
                        90 days access
                    </li>
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-primary" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
                        Priority Gym Floor
                    </li>
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-primary" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
                        Group Classes Included
                    </li>
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-primary" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
                        Steam &amp; Sauna Access
                    </li>
</ul>
<button class="w-full py-5 bg-gradient-to-r from-primary-container to-secondary-container text-on-primary-fixed font-black text-lg rounded-xl shadow-lg active:scale-95 transition-transform">
                    Get Started Pro
                </button>
</div>
<!-- Platinum Plan -->
<div class="bg-surface-container-low p-10 rounded-xl transition-all duration-300 hover:bg-surface-container-high group border border-transparent">
<div class="mb-8">
<span class="text-zinc-500 font-label text-xs tracking-[0.2em] uppercase font-bold">Elite Elite</span>
<h3 class="text-3xl font-headline font-black mt-2">Platinum</h3>
</div>
<div class="mb-10 flex items-baseline gap-1">
<span class="text-4xl font-black font-headline text-on-surface">₹4,999</span>
<span class="text-zinc-500 font-medium">/monthly</span>
</div>
<ul class="space-y-4 mb-12 text-zinc-300">
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-primary text-sm" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
                        365 days access
                    </li>
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-primary text-sm" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
                        24/7 Global Access
                    </li>
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-primary text-sm" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
                        Personal Training (4/mo)
                    </li>
<li class="flex items-center gap-3">
<span class="material-symbols-outlined text-primary text-sm" data-icon="check_circle" style="font-variation-settings: 'FILL' 1;">check_circle</span>
                        Nutritionist Consultations
                    </li>
</ul>
<button class="w-full py-4 border border-outline-variant text-on-surface font-bold rounded-xl hover:bg-on-surface hover:text-background transition-colors active:scale-95">
                    Join Platinum
                </button>
</div>
</section>
<!-- Section 3: FAQ -->
<section class="mt-40 max-w-3xl mx-auto">
<h2 class="font-headline font-black text-4xl uppercase mb-12 text-center tracking-tighter">Frequently Asked <span class="text-primary">Questions</span></h2>
<div class="space-y-4">
<!-- FAQ Item 1 -->
<div class="group">
<button class="w-full py-6 flex justify-between items-center text-left border-b border-zinc-800/50 hover:border-primary-container transition-colors">
<span class="text-lg font-semibold text-on-surface">Can I freeze my membership?</span>
<span class="material-symbols-outlined text-zinc-500 group-hover:text-primary transition-colors" data-icon="expand_more">expand_more</span>
</button>
<div class="hidden p-6 text-zinc-400 leading-relaxed bg-surface-container-low mt-2 rounded-xl">
                        Yes, Pro and Platinum members can freeze their membership for up to 30 days once per year without any additional charges.
                    </div>
</div>
<!-- FAQ Item 2 -->
<div class="group">
<button class="w-full py-6 flex justify-between items-center text-left border-b border-zinc-800/50 hover:border-primary-container transition-colors">
<span class="text-lg font-semibold text-on-surface">Is there a joining fee?</span>
<span class="material-symbols-outlined text-zinc-500 group-hover:text-primary transition-colors" data-icon="expand_more">expand_more</span>
</button>
</div>
<!-- FAQ Item 3 -->
<div class="group">
<button class="w-full py-6 flex justify-between items-center text-left border-b border-zinc-800/50 hover:border-primary-container transition-colors">
<span class="text-lg font-semibold text-on-surface">How can I upgrade my plan?</span>
<span class="material-symbols-outlined text-zinc-500 group-hover:text-primary transition-colors" data-icon="expand_more">expand_more</span>
</button>
</div>
<!-- FAQ Item 4 -->
<div class="group">
<button class="w-full py-6 flex justify-between items-center text-left border-b border-zinc-800/50 hover:border-primary-container transition-colors">
<span class="text-lg font-semibold text-on-surface">What payment methods do you accept?</span>
<span class="material-symbols-outlined text-zinc-500 group-hover:text-primary transition-colors" data-icon="expand_more">expand_more</span>
</button>
</div>
<!-- FAQ Item 5 -->
<div class="group">
<button class="w-full py-6 flex justify-between items-center text-left border-b border-zinc-800/50 hover:border-primary-container transition-colors">
<span class="text-lg font-semibold text-on-surface">Are personal trainers included?</span>
<span class="material-symbols-outlined text-zinc-500 group-hover:text-primary transition-colors" data-icon="expand_more">expand_more</span>
</button>
</div>
</div>
</section>
</main>
<!-- Footer -->
<footer class="bg-[#0e0e13] pt-20 pb-10 mt-20 border-t border-zinc-800/30">
<div class="grid grid-cols-2 md:grid-cols-4 gap-12 px-12 max-w-7xl mx-auto">
<!-- Brand Info -->
<div class="col-span-2 md:col-span-1">
<span class="text-lg font-black text-zinc-100 font-headline italic tracking-tighter mb-6 block uppercase">THE ARENA</span>
<p class="text-zinc-500 font-body text-sm leading-relaxed mb-6">
                    Forging legends through science-backed training and relentless community support. Push your boundaries.
                </p>
<div class="flex gap-4">
<span class="material-symbols-outlined text-zinc-400 hover:text-orange-500 cursor-pointer" data-icon="social_distance">social_distance</span>
<span class="material-symbols-outlined text-zinc-400 hover:text-orange-500 cursor-pointer" data-icon="fitness_center">fitness_center</span>
<span class="material-symbols-outlined text-zinc-400 hover:text-orange-500 cursor-pointer" data-icon="groups">groups</span>
</div>
</div>
<!-- Quick Links -->
<div>
<h4 class="font-headline text-on-surface font-bold text-sm tracking-widest uppercase mb-6">Quick Links</h4>
<ul class="space-y-4 font-inter text-sm tracking-widest uppercase">
<li><a class="text-zinc-500 hover:text-orange-400 transition-colors" href="#">Programs</a></li>
<li><a class="text-zinc-500 hover:text-orange-400 transition-colors" href="#">Trainers</a></li>
<li><a class="text-zinc-500 hover:text-orange-400 transition-colors" href="#">Locations</a></li>
<li><a class="text-zinc-500 hover:text-orange-400 transition-colors" href="#">Membership</a></li>
</ul>
</div>
<!-- Member Links -->
<div>
<h4 class="font-headline text-on-surface font-bold text-sm tracking-widest uppercase mb-6">Member Portal</h4>
<ul class="space-y-4 font-inter text-sm tracking-widest uppercase">
<li><a class="text-zinc-500 hover:text-orange-400 transition-colors" href="#">Login</a></li>
<li><a class="text-zinc-500 hover:text-orange-400 transition-colors" href="#">Schedule</a></li>
<li><a class="text-zinc-500 hover:text-orange-400 transition-colors" href="#">Terms of Service</a></li>
<li><a class="text-zinc-500 hover:text-orange-400 transition-colors" href="#">Privacy Policy</a></li>
</ul>
</div>
<!-- Contact -->
<div>
<h4 class="font-headline text-on-surface font-bold text-sm tracking-widest uppercase mb-6">Contact</h4>
<div class="space-y-4 text-zinc-500 text-sm">
<p class="flex items-center gap-2">
<span class="material-symbols-outlined text-orange-500 text-sm" data-icon="location_on">location_on</span>
                        102, Performance Way, BKC, Mumbai
                    </p>
<p class="flex items-center gap-2">
<span class="material-symbols-outlined text-orange-500 text-sm" data-icon="mail">mail</span>
                        join@obsidianarena.com
                    </p>
<p class="flex items-center gap-2">
<span class="material-symbols-outlined text-orange-500 text-sm" data-icon="call">call</span>
                        +91 98765 43210
                    </p>
</div>
</div>
</div>
<div class="max-w-7xl mx-auto px-12 mt-20 pt-8 border-t border-zinc-800/30 text-center">
<p class="font-inter text-xs tracking-widest uppercase text-zinc-600">© 2024 OBSIDIAN ARENA. PERFORMANCE ENGINEERED.</p>
</div>
</footer>
</body></html>




3. Brand: Break & Build — a premium modern gym.
Style: Dark mode, cinematic, luxury fitness brand aesthetic.
Fonts: Outfit (headings, bold), Inter (body text).
Color palette: Background #0A0A0F (deep dark), Cards #111118, Cards Hover #1A1A24, Elevated #16161F, Surface #1E1E2A, Text Primary #F5F5F7, Text Secondary #A1A1AA, Text Muted #71717A, Primary Orange #FF6B2C, Secondary Purple #7C3AED, Accent Green #06D6A0, Danger Red #FF4757.
Gradient: Orange-to-purple linear gradient used on hero text, CTA buttons, and featured badges.
Shadows: Deep black drop shadows on cards, orange glow on hover for primary elements.
Border radius: 12px for cards, 24px for pricing cards, full pill for buttons.
Style notes: Glassmorphism navbar with blur backdrop, smooth hover transitions (cards lift 4px), staggered fade-in animations on scroll. The website is a multi-page scrollable site with fixed top navigation.

Design a premium dark-mode gym website CLASS SCHEDULE page for "Break & Build" gym. Multi-section scrollable website page, NOT a poster.

TOP NAVIGATION BAR (same fixed glassmorphism navbar):
Left: Brand icon + "Break & Build"
Center: Home, Plans, Classes (active, white), Trainers, About, Contact
Right: "Login" gradient pill button.

SECTION 1 — PAGE HEADER (dark with subtle orange glow):
Heading: "Class Schedule" with "Schedule" in gradient text.
Subtitle: "From high-energy HIIT to calming Yoga — find your perfect class and book your spot."

SECTION 2 — FILTER TABS (horizontal pill tabs):
Tabs: "All" (active, gradient background), "Yoga", "HIIT", "CrossFit", "Zumba", "Spinning"

SECTION 3 — CLASS CARDS GRID (3-column responsive grid):

Card 1:
Top row: "Power Yoga" on left (white bold), "₹350" on right (orange bold 21px).
"Rajesh Kumar" below class name (orange text, 14px).
Bottom: "📅 Sat, Mar 29 ⏰ 6:00 AM" in muted text.
Spots indicator: "8 spots left" in green text.
Dark card background, rounded 16px, subtle border, hover lifts.

Card 2:
"HIIT Blast" on left, "₹500" on right.
"Priya Sharma" in orange.
"📅 Sat, Mar 29 ⏰ 7:30 AM"
"2 spots left" in orange text (low availability).

Card 3:
"CrossFit WOD" on left, "₹600" on right.
"Amit Singh" in orange.
"📅 Sat, Mar 29 ⏰ 9:00 AM"
"🔴 Full" in red text.

Card 4:
"Zumba Dance" on left, "₹400" on right.
"Neha Gupta" in orange.
"📅 Sat, Mar 29 ⏰ 10:30 AM"
"12 spots left" in green.

Card 5:
"Spin Cycle" on left, "₹450" on right.
"Vikram Patel" in orange.
"📅 Sun, Mar 30 ⏰ 6:00 AM"
"5 spots left" in green.

Card 6:
"Stretch & Recover" on left, "₹300" on right.
"Sneha Reddy" in orange.
"📅 Sun, Mar 30 ⏰ 8:00 AM"
"15 spots left" in green.

SECTION 4 — INFO CARDS (slightly lighter background, 3 cards in a row):
Card 1: 📋 icon, "How to Book", "Login to your member portal, navigate to Classes, and tap 'Book' on any upcoming class. Spots are limited!"
Card 2: 💡 icon, "Dynamic Pricing", "Classes with high demand may have surge pricing. Book early for the best rates — prices increase when classes are 80%+ full."
Card 3: 🔄 icon, "Cancellation", "Cancel up to 2 hours before class starts for a full refund. No-shows may affect your booking priority."

BOTTOM — FOOTER (same 4-column layout):
Brand, Quick Links, Members, Contact + copyright bar.

Make this a fully scrollable multi-section website page.

<!DOCTYPE html>

<html class="dark" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>Break &amp; Build | Class Schedule</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Lexend:wght@400;600;800;900&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<script id="tailwind-config">
        tailwind.config = {
            darkMode: "class",
            theme: {
                extend: {
                    colors: {
                        "surface-container-low": "#1b1b20",
                        "surface-dim": "#131318",
                        "on-tertiary-container": "#003928",
                        "tertiary-fixed": "#54fdc4",
                        "surface-container-high": "#2a292f",
                        "outline": "#a98a7f",
                        "on-tertiary-fixed": "#002116",
                        "on-secondary-container": "#c9aeff",
                        "primary-container": "#ff6b2c",
                        "on-background": "#e4e1e9",
                        "on-surface": "#e4e1e9",
                        "surface-container": "#1f1f25",
                        "on-primary": "#5b1b00",
                        "on-error": "#690005",
                        "on-primary-container": "#5c1c00",
                        "on-error-container": "#ffdad6",
                        "surface-bright": "#39383e",
                        "secondary-fixed-dim": "#d2bbff",
                        "secondary-container": "#6001d1",
                        "on-secondary-fixed": "#25005a",
                        "tertiary-container": "#00ae81",
                        "inverse-on-surface": "#303036",
                        "primary": "#ffb59a",
                        "on-tertiary": "#003827",
                        "primary-fixed": "#ffdbcf",
                        "surface-container-highest": "#35343a",
                        "on-primary-fixed": "#380d00",
                        "surface": "#131318",
                        "tertiary": "#27e0a9",
                        "secondary-fixed": "#eaddff",
                        "tertiary-fixed-dim": "#27e0a9",
                        "surface-variant": "#35343a",
                        "inverse-primary": "#a83900",
                        "on-secondary": "#3f008e",
                        "on-primary-fixed-variant": "#802900",
                        "inverse-surface": "#e4e1e9",
                        "background": "#131318",
                        "on-tertiary-fixed-variant": "#00513b",
                        "error": "#ffb4ab",
                        "secondary": "#d2bbff",
                        "primary-fixed-dim": "#ffb59a",
                        "surface-tint": "#ffb59a",
                        "surface-container-lowest": "#0e0e13",
                        "outline-variant": "#594139",
                        "on-secondary-fixed-variant": "#5a00c6",
                        "error-container": "#93000a",
                        "on-surface-variant": "#e2bfb3"
                    },
                    fontFamily: {
                        "headline": ["Lexend"],
                        "body": ["Inter"],
                        "label": ["Inter"]
                    },
                    borderRadius: { "DEFAULT": "0.125rem", "lg": "0.25rem", "xl": "0.5rem", "full": "0.75rem" },
                },
            },
        }
    </script>
<style>
        .material-symbols-outlined {
            font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
        }
        .gradient-text {
            background: linear-gradient(to right, #ff6b2c, #6001d1);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .gradient-bg {
            background: linear-gradient(to right, #ff6b2c, #6001d1);
        }
    </style>
<style>
    body {
      min-height: max(884px, 100dvh);
    }
  </style>
  </head>
<body class="bg-background text-on-background font-body selection:bg-primary selection:text-on-primary">
<!-- TopAppBar -->
<header class="fixed top-0 w-full z-50 bg-surface-container-high/60 backdrop-blur-xl shadow-none hover:shadow-[0_0_24px_rgba(255,107,44,0.04)] transition-all duration-300">
<div class="flex justify-between items-center px-8 h-20 w-full max-w-none">
<div class="flex items-center gap-2">
<span class="material-symbols-outlined text-primary text-3xl" data-icon="fitness_center">fitness_center</span>
<span class="text-2xl font-black text-transparent bg-clip-text bg-gradient-to-r from-[#ff6b2c] to-[#6001d1] font-headline tracking-tighter uppercase">Break &amp; Build</span>
</div>
<nav class="hidden md:flex items-center gap-8 font-headline font-black tracking-tighter uppercase text-sm">
<a class="text-on-surface-variant hover:text-on-surface transition-colors" href="#">Home</a>
<a class="text-on-surface-variant hover:text-on-surface transition-colors" href="#">Plans</a>
<a class="text-[#ffb59a] font-bold border-b-2 border-[#ff6b2c] pb-1" href="#">Classes</a>
<a class="text-on-surface-variant hover:text-on-surface transition-colors" href="#">Trainers</a>
<a class="text-on-surface-variant hover:text-on-surface transition-colors" href="#">About</a>
<a class="text-on-surface-variant hover:text-on-surface transition-colors" href="#">Contact</a>
</nav>
<button class="gradient-bg px-6 py-2.5 rounded-full text-white font-bold text-sm tracking-wide hover:opacity-80 active:scale-95 transition-all duration-200">
                Login
            </button>
</div>
</header>
<main class="pt-20">
<!-- Section 1: Page Header -->
<section class="relative py-24 px-8 overflow-hidden bg-surface-container-lowest">
<div class="absolute top-0 left-1/2 -translate-x-1/2 w-[800px] h-[400px] bg-primary/10 blur-[120px] rounded-full -z-10"></div>
<div class="max-w-7xl mx-auto text-center">
<h1 class="text-5xl md:text-7xl font-headline font-black tracking-tighter uppercase mb-6">
                    Class <span class="gradient-text">Schedule</span>
</h1>
<p class="text-on-surface-variant text-lg md:text-xl max-w-2xl mx-auto font-body">
                    From high-energy HIIT to calming Yoga — find your perfect class and book your spot.
                </p>
</div>
</section>
<!-- Section 2: Filter Tabs -->
<section class="py-8 px-8 bg-surface-container-lowest">
<div class="max-w-7xl mx-auto">
<div class="flex items-center gap-3 overflow-x-auto pb-4 no-scrollbar">
<button class="gradient-bg px-8 py-2.5 rounded-full text-white font-bold text-sm whitespace-nowrap">All</button>
<button class="bg-surface-container-high hover:bg-surface-container-highest px-8 py-2.5 rounded-full text-on-surface-variant hover:text-on-surface font-bold text-sm transition-all whitespace-nowrap">Yoga</button>
<button class="bg-surface-container-high hover:bg-surface-container-highest px-8 py-2.5 rounded-full text-on-surface-variant hover:text-on-surface font-bold text-sm transition-all whitespace-nowrap">HIIT</button>
<button class="bg-surface-container-high hover:bg-surface-container-highest px-8 py-2.5 rounded-full text-on-surface-variant hover:text-on-surface font-bold text-sm transition-all whitespace-nowrap">CrossFit</button>
<button class="bg-surface-container-high hover:bg-surface-container-highest px-8 py-2.5 rounded-full text-on-surface-variant hover:text-on-surface font-bold text-sm transition-all whitespace-nowrap">Zumba</button>
<button class="bg-surface-container-high hover:bg-surface-container-highest px-8 py-2.5 rounded-full text-on-surface-variant hover:text-on-surface font-bold text-sm transition-all whitespace-nowrap">Spinning</button>
</div>
</div>
</section>
<!-- Section 3: Class Cards Grid -->
<section class="py-12 px-8 bg-surface-container-lowest">
<div class="max-w-7xl mx-auto">
<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
<!-- Card 1 -->
<div class="bg-[#111118] border border-white/5 rounded-xl p-6 hover:-translate-y-1 transition-all duration-300 group">
<div class="aspect-video mb-6 overflow-hidden rounded-lg">
<img class="w-full h-full object-cover group-hover:scale-110 transition-transform duration-500" data-alt="serene woman practicing yoga in a dark studio with dramatic warm lighting and soft smoke" src="https://lh3.googleusercontent.com/aida-public/AB6AXuCH_FHRld30gojZYJckg5n7NFaYqCRiDPSZlROA9zYMMtrJB7m3UMcgqfhOb2EN3Lon3QgB2L-NK93yLg0In14Y_sC-Z5QrjpLaTyiCr-egg7T_9GErHHZUQiBe46IWznTutLdVG-WVvMmMb1M30IV5wqFnjRq-j8NqkV717dyO8ZI3cBIwW86XvPiZl5aCGpKmpQZ_04CBQDj3obQ2HB2zddmYSQMWXVTelqGnqdWyLUXeRSYuyoYdRKVMygw1Xnj9ZFgX8iPwmiU"/>
</div>
<div class="flex justify-between items-start mb-4">
<h3 class="text-2xl font-headline font-bold uppercase tracking-tight">Power Yoga</h3>
<span class="text-primary text-xl font-bold">₹350</span>
</div>
<p class="text-primary-container font-semibold mb-4">Rajesh Kumar</p>
<div class="space-y-2 text-on-surface-variant text-sm mb-6">
<div class="flex items-center gap-2">
<span class="material-symbols-outlined text-base" data-icon="calendar_today">calendar_today</span>
                                Sat, Mar 29
                            </div>
<div class="flex items-center gap-2">
<span class="material-symbols-outlined text-base" data-icon="schedule">schedule</span>
                                6:00 AM
                            </div>
</div>
<div class="flex justify-between items-center">
<span class="text-tertiary font-bold text-sm flex items-center gap-1">
<span class="w-2 h-2 rounded-full bg-tertiary"></span> 8 spots left
                            </span>
<button class="text-primary font-bold hover:underline transition-all">Book Now</button>
</div>
</div>
<!-- Card 2 -->
<div class="bg-[#111118] border border-white/5 rounded-xl p-6 hover:-translate-y-1 transition-all duration-300 group">
<div class="aspect-video mb-6 overflow-hidden rounded-lg">
<img class="w-full h-full object-cover group-hover:scale-110 transition-transform duration-500" data-alt="intense gym workout with blurred background of functional training equipment and dynamic lighting" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBBRtLGZ-_HgKNW9BpkNbSojEkEvxce17aUo17hsh-CJ2Uu-QeZDXx9Fengo03Eekdr9THISLgWWwlaqumaIuOvkCMvSlavfPAgc3DkSNVf5yu0agIT6mM1WDCJ_hsJNEEuDdx-vKLno8qBx9oEyKFIC864-zSmdYV9XKcxtTDaed5NmCHmyUxcnkEHPh2b84Msgg70HpLerpWozvwXKXBtbK18CloXFLdsD1HC7hldNaJtZHqLjVHEHWh0ABxMgqCxu7RKnwo3FF0"/>
</div>
<div class="flex justify-between items-start mb-4">
<h3 class="text-2xl font-headline font-bold uppercase tracking-tight">HIIT Blast</h3>
<span class="text-primary text-xl font-bold">₹500</span>
</div>
<p class="text-primary-container font-semibold mb-4">Priya Sharma</p>
<div class="space-y-2 text-on-surface-variant text-sm mb-6">
<div class="flex items-center gap-2">
<span class="material-symbols-outlined text-base" data-icon="calendar_today">calendar_today</span>
                                Sat, Mar 29
                            </div>
<div class="flex items-center gap-2">
<span class="material-symbols-outlined text-base" data-icon="schedule">schedule</span>
                                7:30 AM
                            </div>
</div>
<div class="flex justify-between items-center">
<span class="text-primary-container font-bold text-sm flex items-center gap-1">
<span class="w-2 h-2 rounded-full bg-primary-container"></span> 2 spots left
                            </span>
<button class="text-primary font-bold hover:underline transition-all">Book Now</button>
</div>
</div>
<!-- Card 3 -->
<div class="bg-[#111118] border border-white/5 rounded-xl p-6 hover:-translate-y-1 transition-all duration-300 group opacity-90">
<div class="aspect-video mb-6 overflow-hidden rounded-lg">
<img class="w-full h-full object-cover group-hover:scale-110 transition-transform duration-500" data-alt="professional crossfit athlete lifting heavy weights in a warehouse style gym with cool moody lighting" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAWA4P2paMHzNFeaBk6rSfHCFsH1oqHI3JyDGv-5r8QwnsDnBKMTmH2_ZA3g5OZd5mcbXHDjJ7aIOrbfHDRPZobuvVKUSzu7PjjL9dWb2XEqXnkO9Gi28jbIBHcXHkALgF1Fz0adln23qOKhZ2_17-v-ziwNRp5Lbq9I08Hg83a9g1DRdSrgK81eAE_tEh8E28UIV754laWH8P7F4h_NXsHWJqDzybJ72dNZYUSwjNVO0AkHzxO_SDDsmIrdWl-vhu80s7uRxdD9Fk"/>
</div>
<div class="flex justify-between items-start mb-4">
<h3 class="text-2xl font-headline font-bold uppercase tracking-tight">CrossFit WOD</h3>
<span class="text-primary text-xl font-bold">₹600</span>
</div>
<p class="text-primary-container font-semibold mb-4">Amit Singh</p>
<div class="space-y-2 text-on-surface-variant text-sm mb-6">
<div class="flex items-center gap-2">
<span class="material-symbols-outlined text-base" data-icon="calendar_today">calendar_today</span>
                                Sat, Mar 29
                            </div>
<div class="flex items-center gap-2">
<span class="material-symbols-outlined text-base" data-icon="schedule">schedule</span>
                                9:00 AM
                            </div>
</div>
<div class="flex justify-between items-center">
<span class="text-error font-bold text-sm flex items-center gap-1">
<span class="w-2 h-2 rounded-full bg-error"></span> Full
                            </span>
<button class="text-on-surface-variant font-bold cursor-not-allowed">Waitlist</button>
</div>
</div>
<!-- Card 4 -->
<div class="bg-[#111118] border border-white/5 rounded-xl p-6 hover:-translate-y-1 transition-all duration-300 group">
<div class="aspect-video mb-6 overflow-hidden rounded-lg">
<img class="w-full h-full object-cover group-hover:scale-110 transition-transform duration-500" data-alt="vibrant group dance class with neon lights and high energy movement atmosphere" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAlHsvah45oD37IqENnMpT6XjQpC08OVPNIvCpzpfOiGlwBKq9axlz_nJ4jhgExJTakjWqzcwSUBZtX1HCoz4ddDmpW0B-yAS_9ufPZoJxLIzj7broYsONrXFP-DdGbtGP8XYz-smmt6TusGnMkyJW4Q7K5hbGVnAepQtMIrYlrBjbR9HAb51frTXP0z3itDC-kqpw2C9KUsuC9SiRkS_ypmZK6rklgLfEbyUMrrFsLgIN72AyWKHnhxIIQy5zPdPQeoh149gR7XF4"/>
</div>
<div class="flex justify-between items-start mb-4">
<h3 class="text-2xl font-headline font-bold uppercase tracking-tight">Zumba Dance</h3>
<span class="text-primary text-xl font-bold">₹400</span>
</div>
<p class="text-primary-container font-semibold mb-4">Neha Gupta</p>
<div class="space-y-2 text-on-surface-variant text-sm mb-6">
<div class="flex items-center gap-2">
<span class="material-symbols-outlined text-base" data-icon="calendar_today">calendar_today</span>
                                Sat, Mar 29
                            </div>
<div class="flex items-center gap-2">
<span class="material-symbols-outlined text-base" data-icon="schedule">schedule</span>
                                10:30 AM
                            </div>
</div>
<div class="flex justify-between items-center">
<span class="text-tertiary font-bold text-sm flex items-center gap-1">
<span class="w-2 h-2 rounded-full bg-tertiary"></span> 12 spots left
                            </span>
<button class="text-primary font-bold hover:underline transition-all">Book Now</button>
</div>
</div>
<!-- Card 5 -->
<div class="bg-[#111118] border border-white/5 rounded-xl p-6 hover:-translate-y-1 transition-all duration-300 group">
<div class="aspect-video mb-6 overflow-hidden rounded-lg">
<img class="w-full h-full object-cover group-hover:scale-110 transition-transform duration-500" data-alt="row of spin bikes in a futuristic indoor cycling studio with purple and blue ambient lighting" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAh6a_tPcwBh2U8Xp1emDdoBRObbMs71yA3vL-yGSpT2ipWj2Ghonz4vVN3bZs-W1ge_isCLohzl44vv6qXxMancnShhkmmzW_4gTQJN2zG2co4ivUewXU4HMOtiaalcWdasbEqvhR264xZh9XPWmzD3DxcprK684gWjzzkXp29Su9n6GxZE-YWL17I6abWny8_wJsGL98sORRDrXZxyTqg5TOG7gc3AbaijJr93vyifEv-OaimMzWDWEaboFUGw2yNkV2hj3j0fV0"/>
</div>
<div class="flex justify-between items-start mb-4">
<h3 class="text-2xl font-headline font-bold uppercase tracking-tight">Spin Cycle</h3>
<span class="text-primary text-xl font-bold">₹450</span>
</div>
<p class="text-primary-container font-semibold mb-4">Vikram Patel</p>
<div class="space-y-2 text-on-surface-variant text-sm mb-6">
<div class="flex items-center gap-2">
<span class="material-symbols-outlined text-base" data-icon="calendar_today">calendar_today</span>
                                Sun, Mar 30
                            </div>
<div class="flex items-center gap-2">
<span class="material-symbols-outlined text-base" data-icon="schedule">schedule</span>
                                6:00 AM
                            </div>
</div>
<div class="flex justify-between items-center">
<span class="text-tertiary font-bold text-sm flex items-center gap-1">
<span class="w-2 h-2 rounded-full bg-tertiary"></span> 5 spots left
                            </span>
<button class="text-primary font-bold hover:underline transition-all">Book Now</button>
</div>
</div>
<!-- Card 6 -->
<div class="bg-[#111118] border border-white/5 rounded-xl p-6 hover:-translate-y-1 transition-all duration-300 group">
<div class="aspect-video mb-6 overflow-hidden rounded-lg">
<img class="w-full h-full object-cover group-hover:scale-110 transition-transform duration-500" data-alt="gentle stretching and recovery session on yoga mats with soft natural morning light" src="https://lh3.googleusercontent.com/aida-public/AB6AXuC4fy2uRWqFN5rReAixAW8SMQ0jUx8MSSCR3NTFbGHY7yUg-VZ9K8WDKUV5eBnYjtUxHd4l1wnAislroxI7HLWXAEsssAdOI24wF7M6KyJrR9j-6JW1pceFh_ZANr2v4CyTv5loD2D-Zkns7UjgRotI8tkGvDWWjcHi0vMRWbGMGelOrwuqg0ROIpvruIg-gs39IkNmmkY1dUTn8hpuHJGYWodZdwwZP5sa-yOWees3W3XaQ5UWaolyXIHU3WMxQRZdIyZuAKp4xPw"/>
</div>
<div class="flex justify-between items-start mb-4">
<h3 class="text-2xl font-headline font-bold uppercase tracking-tight">Stretch &amp; Recover</h3>
<span class="text-primary text-xl font-bold">₹300</span>
</div>
<p class="text-primary-container font-semibold mb-4">Sneha Reddy</p>
<div class="space-y-2 text-on-surface-variant text-sm mb-6">
<div class="flex items-center gap-2">
<span class="material-symbols-outlined text-base" data-icon="calendar_today">calendar_today</span>
                                Sun, Mar 30
                            </div>
<div class="flex items-center gap-2">
<span class="material-symbols-outlined text-base" data-icon="schedule">schedule</span>
                                8:00 AM
                            </div>
</div>
<div class="flex justify-between items-center">
<span class="text-tertiary font-bold text-sm flex items-center gap-1">
<span class="w-2 h-2 rounded-full bg-tertiary"></span> 15 spots left
                            </span>
<button class="text-primary font-bold hover:underline transition-all">Book Now</button>
</div>
</div>
</div>
</div>
</section>
<!-- Section 4: Info Cards -->
<section class="py-24 px-8 bg-surface-container-low">
<div class="max-w-7xl mx-auto">
<div class="grid grid-cols-1 md:grid-cols-3 gap-12">
<div class="text-center md:text-left">
<div class="w-16 h-16 bg-surface-container-highest rounded-2xl flex items-center justify-center mb-6 mx-auto md:mx-0">
<span class="material-symbols-outlined text-primary text-3xl" data-icon="assignment">assignment</span>
</div>
<h4 class="text-xl font-headline font-bold mb-4 uppercase tracking-tight">How to Book</h4>
<p class="text-on-surface-variant leading-relaxed">Simply select your desired class and complete the payment. You'll receive a confirmation email and a QR code for check-in at the gym.</p>
</div>
<div class="text-center md:text-left">
<div class="w-16 h-16 bg-surface-container-highest rounded-2xl flex items-center justify-center mb-6 mx-auto md:mx-0">
<span class="material-symbols-outlined text-primary text-3xl" data-icon="lightbulb">lightbulb</span>
</div>
<h4 class="text-xl font-headline font-bold mb-4 uppercase tracking-tight">Dynamic Pricing</h4>
<p class="text-on-surface-variant leading-relaxed">Class rates may vary based on peak hours and trainer expertise. Monthly members get exclusive 20% discounts on all listed prices.</p>
</div>
<div class="text-center md:text-left">
<div class="w-16 h-16 bg-surface-container-highest rounded-2xl flex items-center justify-center mb-6 mx-auto md:mx-0">
<span class="material-symbols-outlined text-primary text-3xl" data-icon="sync">sync</span>
</div>
<h4 class="text-xl font-headline font-bold mb-4 uppercase tracking-tight">Cancellation</h4>
<p class="text-on-surface-variant leading-relaxed">Cancel up to 12 hours before the session for a full refund. Late cancellations may be subject to a nominal fee to accommodate waitlisted users.</p>
</div>
</div>
</div>
</section>
</main>
<!-- Footer -->
<footer class="bg-[#0e0e13] w-full pt-16 pb-8">
<div class="grid grid-cols-1 md:grid-cols-4 gap-12 px-8 max-w-7xl mx-auto border-t border-white/5 pt-12">
<div class="col-span-1 md:col-span-1">
<div class="text-xl font-black text-[#ff6b2c] mb-4 font-headline uppercase tracking-tighter">Break &amp; Build</div>
<p class="text-slate-500 text-sm leading-relaxed mb-6 font-body">Engineered for peak performance and data-driven physical transformation. Your journey starts where your comfort zone ends.</p>
<div class="flex gap-4">
<a class="w-10 h-10 rounded-full border border-white/10 flex items-center justify-center hover:border-primary transition-colors" href="#">
<span class="material-symbols-outlined text-sm" data-icon="public">public</span>
</a>
<a class="w-10 h-10 rounded-full border border-white/10 flex items-center justify-center hover:border-primary transition-colors" href="#">
<span class="material-symbols-outlined text-sm" data-icon="alternate_email">alternate_email</span>
</a>
<a class="w-10 h-10 rounded-full border border-white/10 flex items-center justify-center hover:border-primary transition-colors" href="#">
<span class="material-symbols-outlined text-sm" data-icon="share">share</span>
</a>
</div>
</div>
<div>
<h5 class="text-[#ffb59a] font-headline font-bold uppercase text-sm mb-6 tracking-widest">Quick Links</h5>
<ul class="space-y-4 font-inter text-sm tracking-wide">
<li><a class="text-slate-500 hover:text-white transition-colors" href="#">Home</a></li>
<li><a class="text-slate-500 hover:text-white transition-colors" href="#">Plans</a></li>
<li><a class="text-[#ffb59a]" href="#">Classes</a></li>
<li><a class="text-slate-500 hover:text-white transition-colors" href="#">Trainers</a></li>
</ul>
</div>
<div>
<h5 class="text-[#ffb59a] font-headline font-bold uppercase text-sm mb-6 tracking-widest">Members</h5>
<ul class="space-y-4 font-inter text-sm tracking-wide">
<li><a class="text-slate-500 hover:text-white transition-colors" href="#">Login</a></li>
<li><a class="text-slate-500 hover:text-white transition-colors" href="#">Sign Up</a></li>
<li><a class="text-slate-500 hover:text-white transition-colors" href="#">My Profile</a></li>
<li><a class="text-slate-500 hover:text-white transition-colors" href="#">Booking History</a></li>
</ul>
</div>
<div>
<h5 class="text-[#ffb59a] font-headline font-bold uppercase text-sm mb-6 tracking-widest">Legal</h5>
<ul class="space-y-4 font-inter text-sm tracking-wide">
<li><a class="text-slate-500 hover:text-white transition-colors" href="#">Privacy Policy</a></li>
<li><a class="text-slate-500 hover:text-white transition-colors" href="#">Terms of Service</a></li>
<li><a class="text-slate-500 hover:text-white transition-colors" href="#">Cookie Policy</a></li>
<li><a class="text-slate-500 hover:text-white transition-colors" href="#">Help Center</a></li>
</ul>
</div>
</div>
<div class="mt-16 pt-8 border-t border-white/5 text-center px-8">
<p class="text-slate-500 text-xs tracking-widest uppercase">© 2024 Break &amp; Build. Engineered for Performance.</p>
</div>
</footer>
</body></html>


4. Brand: Break & Build — a premium modern gym.
Style: Dark mode, cinematic, luxury fitness brand aesthetic.
Fonts: Outfit (headings, bold), Inter (body text).
Color palette: Background #0A0A0F (deep dark), Cards #111118, Cards Hover #1A1A24, Elevated #16161F, Surface #1E1E2A, Text Primary #F5F5F7, Text Secondary #A1A1AA, Text Muted #71717A, Primary Orange #FF6B2C, Secondary Purple #7C3AED, Accent Green #06D6A0, Danger Red #FF4757.
Gradient: Orange-to-purple linear gradient used on hero text, CTA buttons, and featured badges.
Shadows: Deep black drop shadows on cards, orange glow on hover for primary elements.
Border radius: 12px for cards, 24px for pricing cards, full pill for buttons.
Style notes: Glassmorphism navbar with blur backdrop, smooth hover transitions (cards lift 4px), staggered fade-in animations on scroll. The website is a multi-page scrollable site with fixed top navigation.

Design a premium dark-mode gym website TRAINERS page for "Break & Build" gym. Multi-section scrollable website page, NOT a poster.

TOP NAVIGATION BAR (same fixed glassmorphism navbar):
Brand icon + "Break & Build" | Home, Plans, Classes, Trainers (active), About, Contact | "Login" gradient pill.

SECTION 1 — PAGE HEADER (dark with orange radial glow):
Heading: "Meet Our Trainers" with "Trainers" in orange-to-purple gradient.
Subtitle: "Nationally certified, passionate, and dedicated to your success. Our trainers bring years of experience across diverse disciplines."

SECTION 2 — TRAINER CARDS GRID (4-column grid, responsive):

Card 1:
Image placeholder: tall rectangular area (280px height) with dark gradient background and large 💪 emoji in the center.
Below image: "Rajesh Kumar" in bold white Outfit (19px).
"Weight Training, Strength" in orange (14px).
"8 years of experience in competitive bodybuilding and strength coaching. NSCA certified." in muted gray (14px), truncated.

Card 2:
Same image placeholder layout.
"Priya Sharma"
"Yoga, Pilates, Meditation"
"Certified RYT-500 yoga instructor with expertise in Hatha, Vinyasa, and restorative practices."

Card 3:
Image placeholder.
"Amit Singh"
"CrossFit, Functional Training"
"L3 CrossFit certified trainer. Former national-level athlete specializing in high-intensity functional programs."

Card 4:
Image placeholder.
"Neha Gupta"
"Zumba, Dance Fitness"
"Licensed Zumba instructor with 6 years of experience making fitness fun through dance."

Card 5:
Image placeholder.
"Vikram Patel"
"Spin, Cardio"
"Cycling enthusiast and certified spin instructor. Specializes in endurance and cardiovascular training."

Card 6:
Image placeholder.
"Sneha Reddy"
"Stretch, Recovery, Yoga"
"Certified physiotherapist and yoga instructor specializing in mobility, recovery, and injury prevention."

Each card: dark background (#111118), border, rounded 16px, overflow hidden. Hover: lifts 4px.

SECTION 3 — CTA (lighter background #111118):
Heading: "Want to Train With the Best?"
Subtitle: "Book a free trial session with any of our trainers and experience the difference."
"Book a Free Trial →" orange-to-purple gradient pill button, centered.

BOTTOM — FOOTER (same 4-column layout):
Brand, Quick Links, Members, Contact + copyright bar.

Make this a fully scrollable multi-section website page.

<!DOCTYPE html>

<html class="dark" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>Trainers | BREAK &amp; BUILD</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@300;400;600;800;900&amp;family=Inter:wght@300;400;600&amp;family=Outfit:wght@400;600;900&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<style>
        .material-symbols-outlined {
            font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
        }
        body {
            background-color: #0e0e13;
            color: #e4e1e9;
            font-family: 'Inter', sans-serif;
        }
        .font-lexend { font-family: 'Lexend', sans-serif; }
        .font-outfit { font-family: 'Outfit', sans-serif; }
    </style>
<script id="tailwind-config">
        tailwind.config = {
          darkMode: "class",
          theme: {
            extend: {
              colors: {
                "on-primary-fixed": "#380d00",
                "surface-container-highest": "#35343a",
                "secondary-fixed": "#eaddff",
                "outline-variant": "#594139",
                "surface-tint": "#ffb59a",
                "background": "#131318",
                "primary-fixed": "#ffdbcf",
                "on-secondary-fixed-variant": "#5a00c6",
                "tertiary-fixed-dim": "#27e0a9",
                "primary-fixed-dim": "#ffb59a",
                "on-primary-container": "#5c1c00",
                "secondary-fixed-dim": "#d2bbff",
                "on-tertiary-container": "#003928",
                "on-tertiary-fixed-variant": "#00513b",
                "inverse-on-surface": "#303036",
                "primary": "#ffb59a",
                "on-error": "#690005",
                "on-surface": "#e4e1e9",
                "primary-container": "#ff6b2c",
                "tertiary": "#27e0a9",
                "surface-container-high": "#2a292f",
                "tertiary-container": "#00ae81",
                "on-background": "#e4e1e9",
                "on-primary-fixed-variant": "#802900",
                "secondary": "#d2bbff",
                "surface-bright": "#39383e",
                "on-secondary-container": "#c9aeff",
                "on-primary": "#5b1b00",
                "on-error-container": "#ffdad6",
                "on-tertiary": "#003827",
                "surface-dim": "#131318",
                "inverse-surface": "#e4e1e9",
                "surface-variant": "#35343a",
                "error-container": "#93000a",
                "error": "#ffb4ab",
                "tertiary-fixed": "#54fdc4",
                "outline": "#a98a7f",
                "on-surface-variant": "#e2bfb3",
                "on-secondary-fixed": "#25005a",
                "surface-container-low": "#1b1b20",
                "surface": "#131318",
                "on-secondary": "#3f008e",
                "inverse-primary": "#a83900",
                "secondary-container": "#6001d1",
                "surface-container-lowest": "#0e0e13",
                "surface-container": "#1f1f25",
                "on-tertiary-fixed": "#002116"
              },
              fontFamily: {
                "headline": ["Lexend"],
                "body": ["Inter"],
                "label": ["Inter"]
              },
              borderRadius: {"DEFAULT": "0.125rem", "lg": "0.25rem", "xl": "0.5rem", "full": "0.75rem"},
            },
          },
        }
    </script>
<style>
    body {
      min-height: max(884px, 100dvh);
    }
  </style>
  </head>
<body class="bg-surface-container-lowest text-on-surface selection:bg-primary-container selection:text-on-primary-container">
<!-- TopAppBar -->
<header class="fixed top-0 w-full z-50 bg-zinc-900/60 dark:bg-zinc-950/60 backdrop-blur-xl shadow-[0_0_24px_rgba(255,107,44,0.04)]">
<nav class="flex justify-between items-center px-8 py-4 max-w-screen-2xl mx-auto">
<div class="flex items-center gap-2">
<span class="material-symbols-outlined text-orange-400 text-2xl" data-icon="fitness_center">fitness_center</span>
<span class="text-2xl font-black tracking-tighter text-transparent bg-clip-text bg-gradient-to-r from-orange-400 to-purple-500 font-lexend uppercase">BREAK &amp; BUILD</span>
</div>
<div class="hidden md:flex items-center gap-8">
<a class="text-zinc-400 hover:text-zinc-100 transition-colors font-lexend font-black tracking-tighter uppercase text-sm" href="#">Home</a>
<a class="text-zinc-400 hover:text-zinc-100 transition-colors font-lexend font-black tracking-tighter uppercase text-sm" href="#">Plans</a>
<a class="text-zinc-400 hover:text-zinc-100 transition-colors font-lexend font-black tracking-tighter uppercase text-sm" href="#">Classes</a>
<a class="text-orange-400 font-bold border-b-2 border-orange-500 font-lexend tracking-tighter uppercase text-sm" href="#">Trainers</a>
</div>
<button class="bg-gradient-to-r from-orange-400 to-purple-600 px-6 py-2 rounded-full font-lexend font-black tracking-tighter text-sm uppercase text-white hover:scale-95 duration-200 transition-all">
                LOGIN
            </button>
</nav>
</header>
<main class="pt-24">
<!-- Section 1: Hero Header -->
<section class="relative overflow-hidden py-24 md:py-32 flex flex-col items-center justify-center text-center px-6">
<div class="absolute inset-0 bg-[radial-gradient(circle_at_center,_var(--tw-gradient-stops))] from-orange-900/20 via-transparent to-transparent pointer-events-none"></div>
<div class="relative z-10 max-w-4xl">
<h1 class="font-lexend text-5xl md:text-7xl font-black tracking-tighter mb-6 uppercase">
                    Meet Our <span class="text-transparent bg-clip-text bg-gradient-to-r from-orange-400 via-pink-500 to-purple-600">Trainers</span>
</h1>
<p class="font-body text-zinc-400 text-lg md:text-xl max-w-2xl mx-auto font-light tracking-wide">
                    Nationally certified, passionate, and dedicated to your success. Engineered for high performance and elite results.
                </p>
</div>
</section>
<!-- Section 2: Trainer Cards Grid -->
<section class="px-6 md:px-12 py-16 max-w-screen-2xl mx-auto">
<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
<!-- Trainer Card 1 -->
<div class="bg-surface-container-low rounded-xl overflow-hidden group hover:bg-surface-container-high transition-all duration-300">
<div class="h-[280px] w-full relative overflow-hidden bg-zinc-900 flex items-center justify-center">
<div class="absolute inset-0 bg-gradient-to-t from-black/80 to-transparent"></div>
<span class="text-6xl group-hover:scale-110 transition-transform duration-500">💪</span>
<img class="absolute inset-0 w-full h-full object-cover mix-blend-overlay opacity-40" data-alt="Powerful male trainer with dark skin and intense focus lifting heavy dumbbells in a moody cinematic gym setting" src="https://lh3.googleusercontent.com/aida-public/AB6AXuA5bIUOgSKgLMntrrZNEct3yfv7wvnis9zhaUJNTIXKnetBvnr9Y9yY-uNxHTJu1fCZNNwvZvNTLLSclyASklxKbWBr00dmUoGpViHeJA9g3lLJLsyYXpp6mZaC6KvGonVACxQbzx-gA97JAKul9dIXcL1Dc73OPA124zdX_CnIbdDG2dN2MxGpL4e5pPXlCRrpX5Ej1Lbz3HGctLpjcOnv2AF3ippgCUCRE5EqyidA7zCLaKS97CEBpu9-K5K7ln51aaNwrlDjLWg"/>
</div>
<div class="p-6">
<p class="font-outfit text-orange-400 text-sm font-semibold uppercase tracking-widest mb-1">Weight Training, Strength</p>
<h3 class="font-outfit text-2xl font-black text-on-surface mb-3 tracking-tight">Rajesh Kumar</h3>
<p class="font-body text-zinc-400 text-sm leading-relaxed mb-4">8 years of experience in sculpting elite athletes and maximizing raw power through precision strength protocols.</p>
<div class="flex items-center gap-2 text-zinc-500 text-xs font-bold uppercase tracking-tighter">
<span class="material-symbols-outlined text-[16px]" data-icon="verified">verified</span>
                            Elite Specialist
                        </div>
</div>
</div>
<!-- Trainer Card 2 -->
<div class="bg-surface-container-low rounded-xl overflow-hidden group hover:bg-surface-container-high transition-all duration-300">
<div class="h-[280px] w-full relative overflow-hidden bg-zinc-900 flex items-center justify-center">
<div class="absolute inset-0 bg-gradient-to-t from-black/80 to-transparent"></div>
<span class="text-6xl group-hover:scale-110 transition-transform duration-500">🧘‍♀️</span>
<img class="absolute inset-0 w-full h-full object-cover mix-blend-overlay opacity-40" data-alt="Athletic woman practicing advanced yoga pose in a dark minimalist studio with soft purple ambient light" src="https://lh3.googleusercontent.com/aida-public/AB6AXuCWFs33chBymrWSBjH7E4c_5tE9GdJSaluyXYrO0fJpLh0WZ4iKLfbzMb0DlRigF5FB9cmYxirNLUXPsXmMUyGesp-jHBJ8Fk_pWSeZHluxNNRK5GB5WYhp8Wqp8G2m_9XxtP0qR4LHSv24NZDVqeazS-80E1Vsx0VBdNpxwZ1U6Np4WLlD8HlTpmllNEUGFdEZSCGaBhh66vLQxZF_WlQKQDLPE7c4x1gqUE0K-FAESlUDs2LBri9yKeagqlFzReOSaE54c19K1cs"/>
</div>
<div class="p-6">
<p class="font-outfit text-orange-400 text-sm font-semibold uppercase tracking-widest mb-1">Yoga, Pilates, Meditation</p>
<h3 class="font-outfit text-2xl font-black text-on-surface mb-3 tracking-tight">Priya Sharma</h3>
<p class="font-body text-zinc-400 text-sm leading-relaxed mb-4">Certified RYT-500 instructor focused on fluid mobility, core stability, and mental clarity through movement.</p>
<div class="flex items-center gap-2 text-zinc-500 text-xs font-bold uppercase tracking-tighter">
<span class="material-symbols-outlined text-[16px]" data-icon="verified">verified</span>
                            RYT-500 Certified
                        </div>
</div>
</div>
<!-- Trainer Card 3 -->
<div class="bg-surface-container-low rounded-xl overflow-hidden group hover:bg-surface-container-high transition-all duration-300">
<div class="h-[280px] w-full relative overflow-hidden bg-zinc-900 flex items-center justify-center">
<div class="absolute inset-0 bg-gradient-to-t from-black/80 to-transparent"></div>
<span class="text-6xl group-hover:scale-110 transition-transform duration-500">🏋️‍♂️</span>
<img class="absolute inset-0 w-full h-full object-cover mix-blend-overlay opacity-40" data-alt="Intense athlete doing functional crossfit training with heavy equipment in a gritty industrial style gym" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAlND8HqMEGyQ3wTVYmHRHNP3H-e3pl78Glg0y-EBafTUkCZvrXKArGpfg2QrROKdxk7OFsF0-bsaZaEiI36R7Rkbhk1xjWPv86ciG_0WHAfllnzslgIrZVjfU425AuuZtsyUgOqImqI9JAV9xWzUkjNx9Zku-aDk7X1Nygb3HuOptqiJH-UYQzyKteqsMSuygDTfZdw32mbg2RV7wTjQZbCfSu7gKiZXigEcHfUgrA_FEKb7mZhjfQAgoNee3kS-nv0kbUD4E6gB4"/>
</div>
<div class="p-6">
<p class="font-outfit text-orange-400 text-sm font-semibold uppercase tracking-widest mb-1">CrossFit, Functional Training</p>
<h3 class="font-outfit text-2xl font-black text-on-surface mb-3 tracking-tight">Amit Singh</h3>
<p class="font-body text-zinc-400 text-sm leading-relaxed mb-4">L3 CrossFit certified coach with a passion for high-intensity metabolic conditioning and explosive power.</p>
<div class="flex items-center gap-2 text-zinc-500 text-xs font-bold uppercase tracking-tighter">
<span class="material-symbols-outlined text-[16px]" data-icon="verified">verified</span>
                            Level 3 Coach
                        </div>
</div>
</div>
<!-- Trainer Card 4 -->
<div class="bg-surface-container-low rounded-xl overflow-hidden group hover:bg-surface-container-high transition-all duration-300">
<div class="h-[280px] w-full relative overflow-hidden bg-zinc-900 flex items-center justify-center">
<div class="absolute inset-0 bg-gradient-to-t from-black/80 to-transparent"></div>
<span class="text-6xl group-hover:scale-110 transition-transform duration-500">💃</span>
<img class="absolute inset-0 w-full h-full object-cover mix-blend-overlay opacity-40" data-alt="Energetic dance fitness instructor leading a class in a dynamic studio with neon light trails and high energy" src="https://lh3.googleusercontent.com/aida-public/AB6AXuB40BRboaDGxBI9pWNJpTDzhl0JiEbEX9u5a24aN2hAd1E3KaZIbRSmyfmB1Pg8cIkppyENU8sRxWdzpJjcUV3UqhcxIJNDJSOnPTbaDm8hlO3DqNNbEVgsIpMlOAWPo59AQzJVx8m7n7tRIKwygQ_YMwcYqdmFkEgEiNR_bCypiyX1s3G7vS1eFrKdx8JL3BvZLiRi6gc4ww5Q0O8CPfy_AgufhXkt1QuF0iF23lrU7iYzYtGwppzI8wX5mLmpgAXdiuKki4Hma5k"/>
</div>
<div class="p-6">
<p class="font-outfit text-orange-400 text-sm font-semibold uppercase tracking-widest mb-1">Zumba, Dance Fitness</p>
<h3 class="font-outfit text-2xl font-black text-on-surface mb-3 tracking-tight">Neha Gupta</h3>
<p class="font-body text-zinc-400 text-sm leading-relaxed mb-4">Licensed Zumba instructor who blends high-energy rhythm with functional cardio for a total body burn.</p>
<div class="flex items-center gap-2 text-zinc-500 text-xs font-bold uppercase tracking-tighter">
<span class="material-symbols-outlined text-[16px]" data-icon="verified">verified</span>
                            Licensed Pro
                        </div>
</div>
</div>
<!-- Trainer Card 5 -->
<div class="bg-surface-container-low rounded-xl overflow-hidden group hover:bg-surface-container-high transition-all duration-300">
<div class="h-[280px] w-full relative overflow-hidden bg-zinc-900 flex items-center justify-center">
<div class="absolute inset-0 bg-gradient-to-t from-black/80 to-transparent"></div>
<span class="text-6xl group-hover:scale-110 transition-transform duration-500">🚴‍♂️</span>
<img class="absolute inset-0 w-full h-full object-cover mix-blend-overlay opacity-40" data-alt="Man on a stationary bike in a high-tech dark cycle studio with dramatic backlighting and smoke effects" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAse3t9dkjpb0zCxo6V_7Z0G6dKQQgFrDumWy7phYTkp2_uzT8u4nRp_hY4EkvV6Zq9l4KSwXXSCgWlujNWOqAYo6-PXl0AbhzTC4bsNdLjY49ox3JoNCCO9DfSHUeVB6esxElkK2Ky3AA_wtKFxPMLCAMOpA0Qd095WcbVOzuwQUDLulH5FJUQq1T3HR9jHp2wCGoY2Myl1dbfp5DL2P5g-5st5Ob1t4voSF4pzqohuLoYPEVTL_ZGJ-nAxrF-QsVPihk_3SlFQ7I"/>
</div>
<div class="p-6">
<p class="font-outfit text-orange-400 text-sm font-semibold uppercase tracking-widest mb-1">Spin, Cardio</p>
<h3 class="font-outfit text-2xl font-black text-on-surface mb-3 tracking-tight">Vikram Patel</h3>
<p class="font-body text-zinc-400 text-sm leading-relaxed mb-4">Certified spin instructor specializing in endurance building and peak cardiovascular performance training.</p>
<div class="flex items-center gap-2 text-zinc-500 text-xs font-bold uppercase tracking-tighter">
<span class="material-symbols-outlined text-[16px]" data-icon="verified">verified</span>
                            Endurance Expert
                        </div>
</div>
</div>
<!-- Trainer Card 6 -->
<div class="bg-surface-container-low rounded-xl overflow-hidden group hover:bg-surface-container-high transition-all duration-300">
<div class="h-[280px] w-full relative overflow-hidden bg-zinc-900 flex items-center justify-center">
<div class="absolute inset-0 bg-gradient-to-t from-black/80 to-transparent"></div>
<span class="text-6xl group-hover:scale-110 transition-transform duration-500">✨</span>
<img class="absolute inset-0 w-full h-full object-cover mix-blend-overlay opacity-40" data-alt="Woman performing a deep stretch on a mat in a serene dimly lit space with soft teal accents" src="https://lh3.googleusercontent.com/aida-public/AB6AXuD2DIaamJJvdx_-__S0ddvbKynaRuazLxpj7m7cKCWKOjTe2RQlrSIZlnNvymFFPwoPiYBcXz1zuKj7fRBa_80Epnqqp70REyop0OA8-J9iYCjdkkWk4bX5vjuuuey1q9juKKrxgoE-VUCTA_0gdcaFNB8Kni5dQ5-0aZiX6P3TJ5InspqMvqLMEOA8QRo91CFI5GmzwpLh8IDdPbvaw4eCOjfbB-Ue08lvfxM5WN5Z7d1noW0jHN2gH0GgqffdXU1We9PONddFs1c"/>
</div>
<div class="p-6">
<p class="font-outfit text-orange-400 text-sm font-semibold uppercase tracking-widest mb-1">Stretch, Recovery, Yoga</p>
<h3 class="font-outfit text-2xl font-black text-on-surface mb-3 tracking-tight">Sneha Reddy</h3>
<p class="font-body text-zinc-400 text-sm leading-relaxed mb-4">Certified physiotherapist focused on injury prevention, active recovery protocols, and structural balance.</p>
<div class="flex items-center gap-2 text-zinc-500 text-xs font-bold uppercase tracking-tighter">
<span class="material-symbols-outlined text-[16px]" data-icon="verified">verified</span>
                            Physio-Expert
                        </div>
</div>
</div>
</div>
</section>
<!-- Section 3: CTA -->
<section class="py-24 px-6 md:px-12 bg-surface-container-low relative overflow-hidden">
<div class="absolute right-0 bottom-0 opacity-10 pointer-events-none transform translate-x-1/4 translate-y-1/4">
<span class="material-symbols-outlined text-[30rem] text-orange-400" data-icon="fitness_center">fitness_center</span>
</div>
<div class="max-w-screen-2xl mx-auto flex flex-col items-center text-center relative z-10">
<h2 class="font-lexend text-4xl md:text-6xl font-black tracking-tighter mb-8 uppercase leading-none">
                    Want to Train <br class="hidden md:block"/> With the Best?
                </h2>
<button class="bg-gradient-to-r from-orange-500 via-pink-600 to-purple-600 px-10 py-5 rounded-full font-lexend font-black tracking-tighter text-lg uppercase text-white hover:scale-105 duration-300 transition-all flex items-center gap-3 group shadow-[0_0_40px_rgba(255,107,44,0.2)]">
                    Book a Free Trial 
                    <span class="material-symbols-outlined group-hover:translate-x-1 transition-transform" data-icon="arrow_forward">arrow_forward</span>
</button>
</div>
</section>
</main>
<!-- Footer -->
<footer class="bg-zinc-950 dark:bg-black w-full py-16 px-12 border-t border-zinc-800/20">
<div class="grid grid-cols-1 md:grid-cols-4 gap-12 max-w-screen-2xl mx-auto">
<div class="space-y-6">
<div class="flex items-center gap-2">
<span class="material-symbols-outlined text-orange-400" data-icon="fitness_center">fitness_center</span>
<span class="text-lg font-black text-zinc-100 font-lexend tracking-tighter uppercase">BREAK &amp; BUILD</span>
</div>
<p class="text-zinc-500 text-xs font-body leading-relaxed max-w-xs uppercase tracking-wider">
                    Forging elite performance through science, sweat, and discipline. The obsidian arena for those who refuse to settle.
                </p>
</div>
<div class="space-y-6">
<h4 class="text-zinc-100 font-lexend font-black text-sm uppercase tracking-widest">Explore</h4>
<ul class="space-y-3">
<li><a class="font-lexend font-light tracking-wide text-xs uppercase text-zinc-500 hover:text-purple-400 transition-colors duration-300" href="#">Programs</a></li>
<li><a class="font-lexend font-light tracking-wide text-xs uppercase text-zinc-500 hover:text-purple-400 transition-colors duration-300" href="#">Trainers</a></li>
<li><a class="font-lexend font-light tracking-wide text-xs uppercase text-zinc-500 hover:text-purple-400 transition-colors duration-300" href="#">Locations</a></li>
<li><a class="font-lexend font-light tracking-wide text-xs uppercase text-zinc-500 hover:text-purple-400 transition-colors duration-300" href="#">Membership</a></li>
</ul>
</div>
<div class="space-y-6">
<h4 class="text-zinc-100 font-lexend font-black text-sm uppercase tracking-widest">Connect</h4>
<ul class="space-y-3">
<li><a class="font-lexend font-light tracking-wide text-xs uppercase text-zinc-500 hover:text-purple-400 transition-colors duration-300" href="#">Portal</a></li>
<li><a class="font-lexend font-light tracking-wide text-xs uppercase text-zinc-500 hover:text-purple-400 transition-colors duration-300" href="#">Support</a></li>
<li><a class="font-lexend font-light tracking-wide text-xs uppercase text-zinc-500 hover:text-purple-400 transition-colors duration-300" href="#">Privacy</a></li>
<li><a class="font-lexend font-light tracking-wide text-xs uppercase text-zinc-500 hover:text-purple-400 transition-colors duration-300" href="#">Contact</a></li>
</ul>
</div>
<div class="space-y-6">
<h4 class="text-zinc-100 font-lexend font-black text-sm uppercase tracking-widest">Social</h4>
<div class="flex gap-4">
<a class="w-10 h-10 rounded-full border border-zinc-800 flex items-center justify-center text-zinc-500 hover:border-orange-500 hover:text-orange-500 transition-all" href="#">
<span class="material-symbols-outlined text-[20px]" data-icon="camera_alt">camera_alt</span>
</a>
<a class="w-10 h-10 rounded-full border border-zinc-800 flex items-center justify-center text-zinc-500 hover:border-orange-500 hover:text-orange-500 transition-all" href="#">
<span class="material-symbols-outlined text-[20px]" data-icon="videocam">videocam</span>
</a>
<a class="w-10 h-10 rounded-full border border-zinc-800 flex items-center justify-center text-zinc-500 hover:border-orange-500 hover:text-orange-500 transition-all" href="#">
<span class="material-symbols-outlined text-[20px]" data-icon="share">share</span>
</a>
</div>
</div>
</div>
<div class="mt-20 border-t border-zinc-800/20 pt-8 text-center">
<p class="font-lexend font-light tracking-wide text-xs uppercase text-zinc-600">© 2024 BREAK &amp; BUILD. ENGINEERED FOR PERFORMANCE.</p>
</div>
</footer>
</body></html>


5. Brand: Break & Build — a premium modern gym.
Style: Dark mode, cinematic, luxury fitness brand aesthetic.
Fonts: Outfit (headings, bold), Inter (body text).
Color palette: Background #0A0A0F (deep dark), Cards #111118, Cards Hover #1A1A24, Elevated #16161F, Surface #1E1E2A, Text Primary #F5F5F7, Text Secondary #A1A1AA, Text Muted #71717A, Primary Orange #FF6B2C, Secondary Purple #7C3AED, Accent Green #06D6A0, Danger Red #FF4757.
Gradient: Orange-to-purple linear gradient used on hero text, CTA buttons, and featured badges.
Shadows: Deep black drop shadows on cards, orange glow on hover for primary elements.
Border radius: 12px for cards, 24px for pricing cards, full pill for buttons.
Style notes: Glassmorphism navbar with blur backdrop, smooth hover transitions (cards lift 4px), staggered fade-in animations on scroll. The website is a multi-page scrollable site with fixed top navigation.

Design a premium dark-mode gym website ABOUT US page for "Break & Build" gym. Multi-section scrollable website page, NOT a poster.

TOP NAVIGATION BAR (same fixed glassmorphism navbar):
Brand icon + "Break & Build" | Home, Plans, Classes, Trainers, About (active), Contact | "Login" gradient pill.

SECTION 1 — PAGE HEADER (dark with orange glow):
Heading: "About Break & Build" with "Break & Build" in gradient.
Subtitle: "More than a gym — we're a community dedicated to helping you become the strongest version of yourself."

SECTION 2 — STORY + VALUES (2-column layout, dark background):

LEFT COLUMN (60%):
Subheading: "Built by Fitness Lovers, For Fitness Lovers." in bold white Outfit.
Paragraph 1: "Break & Build was founded with a simple mission: make world-class fitness accessible to everyone. We believe that the right environment, equipment, and guidance can transform not just your body, but your entire life."
Paragraph 2: "Our facility features cutting-edge equipment, spacious training areas, and a team of certified professionals who are as passionate about your goals as you are."
Paragraph 3: "Whether you're a beginner starting your fitness journey or an athlete pushing for your next personal best — there's a place for you at Break & Build."
All paragraphs in muted gray (#A1A1AA), line-height 1.8.

RIGHT COLUMN (40%):
Three stacked cards:
Card 1: 🎯 icon, "Our Mission", "To empower every individual to break their limits and build the best version of themselves."
Card 2: 👁️ icon, "Our Vision", "To be the most member-centric, technology-driven fitness facility in the region."
Card 3: 💎 icon, "Our Values", "Integrity, community, innovation, and relentless pursuit of excellence in everything we do."
Each card: dark card bg, border, rounded 16px, icon in orange-tinted square.

SECTION 3 — FACILITY STATS (lighter background #111118):
Four stats in a row:
"2024" / "Founded"
"10,000+" / "Sq. Ft. Facility"
"100+" / "Modern Equipment"
"7 Days" / "Open Weekly"
Large gradient numbers (45px Outfit 900), muted labels below.

SECTION 4 — FACILITY HIGHLIGHTS (3 cards in a row):
Card 1: 🏋️ icon, "State-of-the-Art Equipment", "From Olympic platforms to cable machines, we have every piece of equipment you need to train like a pro."
Card 2: 🛁 icon, "Premium Amenities", "Steam rooms, sauna, fresh towels, premium locker rooms, and a protein shake bar — everything under one roof."
Card 3: 📡 icon, "Smart Technology", "Biometric check-in, progress tracking dashboard, and AI-powered insights to optimize your fitness journey."

BOTTOM — FOOTER (same 4-column layout):
Brand, Quick Links, Members, Contact + copyright bar.

Make this a fully scrollable multi-section website page.

<!DOCTYPE html>

<html class="dark" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>About Us | The Obsidian Arena</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@100..900&amp;family=Inter:wght@100..900&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<script id="tailwind-config">
      tailwind.config = {
        darkMode: "class",
        theme: {
          extend: {
            colors: {
              "background": "#131318",
              "tertiary-container": "#00ae81",
              "on-secondary-container": "#c9aeff",
              "on-error": "#690005",
              "outline-variant": "#594139",
              "on-error-container": "#ffdad6",
              "on-tertiary-fixed": "#002116",
              "secondary-fixed-dim": "#d2bbff",
              "primary-fixed-dim": "#ffb59a",
              "primary-fixed": "#ffdbcf",
              "on-surface-variant": "#e2bfb3",
              "surface-container-low": "#1b1b20",
              "outline": "#a98a7f",
              "secondary": "#d2bbff",
              "tertiary": "#27e0a9",
              "on-secondary-fixed-variant": "#5a00c6",
              "surface-container-highest": "#35343a",
              "tertiary-fixed": "#54fdc4",
              "surface-variant": "#35343a",
              "secondary-fixed": "#eaddff",
              "primary": "#ffb59a",
              "on-secondary-fixed": "#25005a",
              "error": "#ffb4ab",
              "on-primary-fixed-variant": "#802900",
              "on-primary": "#5b1b00",
              "surface-container-lowest": "#0e0e13",
              "primary-container": "#ff6b2c",
              "on-surface": "#e4e1e9",
              "inverse-primary": "#a83900",
              "surface-dim": "#131318",
              "inverse-on-surface": "#303036",
              "surface-container-high": "#2a292f",
              "on-tertiary": "#003827",
              "on-primary-fixed": "#380d00",
              "error-container": "#93000a",
              "surface-bright": "#39383e",
              "on-tertiary-fixed-variant": "#00513b",
              "surface-tint": "#ffb59a",
              "tertiary-fixed-dim": "#27e0a9",
              "surface-container": "#1f1f25",
              "surface": "#131318",
              "on-secondary": "#3f008e",
              "secondary-container": "#6001d1",
              "on-tertiary-container": "#003928",
              "on-background": "#e4e1e9",
              "inverse-surface": "#e4e1e9",
              "on-primary-container": "#5c1c00"
            },
            fontFamily: {
              "headline": ["Lexend"],
              "body": ["Inter"],
              "label": ["Inter"]
            },
            borderRadius: {"DEFAULT": "0.125rem", "lg": "0.25rem", "xl": "0.5rem", "full": "0.75rem"},
          },
        },
      }
    </script>
<style>
      .material-symbols-outlined {
        font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
      }
      .text-gradient-primary {
        background: linear-gradient(to right, #ff6b2c, #6001d1);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
      }
      body {
        background-color: #0e0e13;
        color: #e4e1e9;
        font-family: 'Inter', sans-serif;
      }
    </style>
<style>
    body {
      min-height: max(884px, 100dvh);
    }
  </style>
  </head>
<body class="selection:bg-primary-container selection:text-white">
<!-- TopAppBar -->
<nav class="fixed top-0 w-full z-50 bg-surface-container-high/60 backdrop-blur-xl flex justify-between items-center px-8 h-20 max-w-full mx-auto">
<div class="flex items-center gap-2">
<span class="material-symbols-outlined text-orange-500 text-3xl" data-icon="fitness_center">fitness_center</span>
<span class="text-2xl font-black bg-gradient-to-r from-[#ff6b2c] to-[#6001d1] bg-clip-text text-transparent font-lexend tracking-tight uppercase">The Obsidian Arena</span>
</div>
<div class="hidden md:flex gap-8 items-center font-lexend text-sm font-bold tracking-widest uppercase">
<a class="text-slate-400 hover:text-white transition-colors" href="#">Home</a>
<a class="text-slate-400 hover:text-white transition-colors" href="#">Plans</a>
<a class="text-[#ffb59a] border-b-2 border-[#ff6b2c] pb-1" href="#">About</a>
<a class="text-slate-400 hover:text-white transition-colors" href="#">Contact</a>
</div>
<button class="bg-primary-container text-white px-6 py-2 rounded-xl font-bold tracking-tight hover:scale-95 active:scale-90 transition-transform">JOIN NOW</button>
</nav>
<main class="pt-32 pb-20 overflow-x-hidden">
<!-- SECTION 1 — PAGE HEADER -->
<section class="max-w-7xl mx-auto px-8 mb-24 text-center md:text-left">
<h1 class="font-headline font-black text-5xl md:text-7xl lg:text-8xl tracking-tighter leading-none mb-6">
                About <span class="text-gradient-primary">Break &amp; Build</span>
</h1>
<p class="max-w-2xl text-on-surface-variant font-body text-lg md:text-xl leading-relaxed opacity-80">
                More than a gym — we're a community dedicated to helping you become the strongest version of yourself.
            </p>
</section>
<!-- SECTION 2 — STORY + VALUES -->
<section class="max-w-7xl mx-auto px-8 grid grid-cols-1 lg:grid-cols-2 gap-16 mb-32 items-start">
<div class="space-y-8">
<h2 class="font-headline font-black text-3xl md:text-4xl text-on-surface">Built by Fitness Lovers, For Fitness Lovers.</h2>
<div class="space-y-6 text-[#A1A1AA] leading-[1.8] font-body text-lg">
<p>At Break &amp; Build, we believe that true transformation happens in the crucible of intensity. Our philosophy is rooted in the scientific principles of hypertrophy and structural integrity—breaking down your current limits to build a more resilient foundation.</p>
<p>Founded on the edge of the obsidian-dark performance movement, we've engineered an environment that eliminates distractions and maximizes focus. Every square foot of our arena is designed to provoke progress and demand excellence from every athlete who steps inside.</p>
<p>Whether you are a professional competitor or starting your first week, our community provides the technical expertise and the visceral energy required to transcend your peak performance goals. This is where engineering meets sweat.</p>
</div>
</div>
<div class="flex flex-col gap-6">
<!-- Mission Card -->
<div class="bg-surface-container-low p-8 rounded-[16px] flex items-start gap-6 group hover:bg-surface-container transition-colors duration-300">
<div class="bg-primary/10 p-4 rounded-xl">
<span class="material-symbols-outlined text-primary text-3xl" data-icon="target">target</span>
</div>
<div>
<h3 class="font-headline font-bold text-xl text-white mb-2 uppercase tracking-wide">Mission</h3>
<p class="text-on-surface-variant/70 text-sm leading-relaxed">To provide the high-performance infrastructure and elite coaching necessary for human optimization.</p>
</div>
</div>
<!-- Vision Card -->
<div class="bg-surface-container-low p-8 rounded-[16px] flex items-start gap-6 group hover:bg-surface-container transition-colors duration-300">
<div class="bg-primary/10 p-4 rounded-xl">
<span class="material-symbols-outlined text-primary text-3xl" data-icon="visibility">visibility</span>
</div>
<div>
<h3 class="font-headline font-bold text-xl text-white mb-2 uppercase tracking-wide">Vision</h3>
<p class="text-on-surface-variant/70 text-sm leading-relaxed">To redefine the standard of physical conditioning and mental resilience globally through technical precision.</p>
</div>
</div>
<!-- Values Card -->
<div class="bg-surface-container-low p-8 rounded-[16px] flex items-start gap-6 group hover:bg-surface-container transition-colors duration-300">
<div class="bg-primary/10 p-4 rounded-xl">
<span class="material-symbols-outlined text-primary text-3xl" data-icon="diamond">diamond</span>
</div>
<div>
<h3 class="font-headline font-bold text-xl text-white mb-2 uppercase tracking-wide">Values</h3>
<p class="text-on-surface-variant/70 text-sm leading-relaxed">Integrity, Intensity, and Innovation. We value the hard work done in the dark that shines in the light.</p>
</div>
</div>
</div>
</section>
<!-- SECTION 3 — FACILITY STATS -->
<section class="bg-[#111118] py-24 border-y border-white/5 mb-32">
<div class="max-w-7xl mx-auto px-8">
<div class="grid grid-cols-2 lg:grid-cols-4 gap-12 text-center">
<div class="space-y-2">
<div class="font-headline font-black text-5xl md:text-6xl text-gradient-primary tracking-tighter">2024</div>
<div class="font-label text-slate-500 uppercase tracking-widest text-xs">Founded</div>
</div>
<div class="space-y-2">
<div class="font-headline font-black text-5xl md:text-6xl text-gradient-primary tracking-tighter">10,000+</div>
<div class="font-label text-slate-500 uppercase tracking-widest text-xs">Sq. Ft. Facility</div>
</div>
<div class="space-y-2">
<div class="font-headline font-black text-5xl md:text-6xl text-gradient-primary tracking-tighter">100+</div>
<div class="font-label text-slate-500 uppercase tracking-widest text-xs">Modern Equipment</div>
</div>
<div class="space-y-2">
<div class="font-headline font-black text-5xl md:text-6xl text-gradient-primary tracking-tighter">7 Days</div>
<div class="font-label text-slate-500 uppercase tracking-widest text-xs">Open Weekly</div>
</div>
</div>
</div>
</section>
<!-- SECTION 4 — FACILITY HIGHLIGHTS -->
<section class="max-w-7xl mx-auto px-8 mb-32">
<div class="mb-16">
<h2 class="font-headline font-black text-4xl mb-4 uppercase tracking-tight">The Arena Environment</h2>
<div class="h-1 w-24 bg-gradient-to-r from-primary to-secondary"></div>
</div>
<div class="grid grid-cols-1 md:grid-cols-3 gap-8">
<!-- Highlight 1 -->
<div class="relative group h-[450px] overflow-hidden rounded-xl">
<img alt="Equipment" class="absolute inset-0 w-full h-full object-cover grayscale transition-transform duration-700 group-hover:scale-110 group-hover:grayscale-0" data-alt="Modern gym interior with high-end black iron weightlifting equipment and dramatic overhead industrial lighting in a dark obsidian room" src="https://lh3.googleusercontent.com/aida-public/AB6AXuDJmRMCnc67oXLnJP2-VYjfGPcTrtQPrkuizjNjepzJlsoQLuYtF5XSTgNf7r9LvGBf0zIhow7e0mlJEysUcuKtqLiHMDUvpC4GBJ8NkesG0Nb2fATzBS7ojRT5PnGboN5tiyTYdatu7IzAPZhaPu05tiCH5xlAQQQiYMrDb4OqhRwxGYYmaJ8A9NFUyGPjNeCN622CRTEwhszgfRM0ojsDHuE3PRRLptdN9WJ5GjJD54ggKFMN3SvuUAsBPBedNg3IvdtqMj9_B_8"/>
<div class="absolute inset-0 bg-gradient-to-t from-background via-background/40 to-transparent"></div>
<div class="absolute bottom-0 p-8">
<div class="bg-primary-container p-3 w-fit rounded-full mb-4">
<span class="material-symbols-outlined text-white" data-icon="fitness_center">fitness_center</span>
</div>
<h4 class="font-headline font-extrabold text-2xl text-white mb-2">State-of-the-Art Equipment</h4>
<p class="text-on-surface-variant text-sm opacity-0 group-hover:opacity-100 transition-opacity duration-300">Precision-engineered machinery for maximum mechanical tension and safety.</p>
</div>
</div>
<!-- Highlight 2 -->
<div class="relative group h-[450px] overflow-hidden rounded-xl">
<img alt="Amenities" class="absolute inset-0 w-full h-full object-cover grayscale transition-transform duration-700 group-hover:scale-110 group-hover:grayscale-0" data-alt="Luxury gym locker room with dark stone textures, soft warm glow lighting, and premium wooden benches and minimalist design" src="https://lh3.googleusercontent.com/aida-public/AB6AXuCkypr5Kefpyzh4mCQkteoymeVgDtX1fzDM_6q6TqAEYv-PUapkxq-NzoyYirEV4XEVjaCkD0vavwpSD1hrzZliHpSRdtQsdFAE9Rimnj-p5TYRkmS7qtU-uVqLWY9ZLcNRDBwZ9CtRzjZYPsN_lJ_FfVHgXVjH6qwOyDovgoCoFu7t62GoSl2-49Ix-NlN-ReqKFRYfmQONEEA4n-6nxzCZZ-rI0wg0VNniSV_abRT9ewASPke0eI0JU6vloCqyMz2QSFkc90Gtgk"/>
<div class="absolute inset-0 bg-gradient-to-t from-background via-background/40 to-transparent"></div>
<div class="absolute bottom-0 p-8">
<div class="bg-primary-container p-3 w-fit rounded-full mb-4">
<span class="material-symbols-outlined text-white" data-icon="bathtub">bathtub</span>
</div>
<h4 class="font-headline font-extrabold text-2xl text-white mb-2">Premium Amenities</h4>
<p class="text-on-surface-variant text-sm opacity-0 group-hover:opacity-100 transition-opacity duration-300">Recovery-focused facilities including cryo-therapy, saunas, and luxury changing rooms.</p>
</div>
</div>
<!-- Highlight 3 -->
<div class="relative group h-[450px] overflow-hidden rounded-xl">
<img alt="Technology" class="absolute inset-0 w-full h-full object-cover grayscale transition-transform duration-700 group-hover:scale-110 group-hover:grayscale-0" data-alt="Athlete using a high-tech digital performance tracking screen in a dimly lit modern fitness center environment" src="https://lh3.googleusercontent.com/aida-public/AB6AXuClE4NPBo5PalIN1jAdMpz5Xx7cC_TTntjJaFS4MU8W0ci2nZkJ6-FyQ5RdAvtglpt9hhLE9FlmCfPTpVk-g0kDeIy6kj8A578OKDoEyKN33kUNP1W5z_EcM7814f8xSb1EmljgAAz0hilkHa8TSa9IoMA3x2PTeABWM_QRL_lW0BAOEmChTNhQtV7kYXwOGCTnLbFd-ga8pkDn6W6gFtVwh35L2A7t0FX7UTedgNU7d_eIjNugss_Rwi3czVrArJASC68RuCavNBk"/>
<div class="absolute inset-0 bg-gradient-to-t from-background via-background/40 to-transparent"></div>
<div class="absolute bottom-0 p-8">
<div class="bg-primary-container p-3 w-fit rounded-full mb-4">
<span class="material-symbols-outlined text-white" data-icon="sensors">sensors</span>
</div>
<h4 class="font-headline font-extrabold text-2xl text-white mb-2">Smart Technology</h4>
<p class="text-on-surface-variant text-sm opacity-0 group-hover:opacity-100 transition-opacity duration-300">Integrated biometric tracking and real-time performance analytics for data-driven results.</p>
</div>
</div>
</div>
</section>
<!-- CTA SECTION -->
<section class="max-w-7xl mx-auto px-8 mb-32">
<div class="bg-gradient-to-br from-surface-container-high to-surface-container-lowest p-12 md:p-20 rounded-3xl relative overflow-hidden flex flex-col items-center text-center">
<div class="absolute top-0 right-0 w-96 h-96 bg-primary/10 blur-[120px] -mr-48 -mt-48"></div>
<div class="absolute bottom-0 left-0 w-96 h-96 bg-secondary/10 blur-[120px] -ml-48 -mb-48"></div>
<h2 class="font-headline font-black text-4xl md:text-6xl mb-8 leading-tight">Ready to break your <br/><span class="text-gradient-primary">current limits?</span></h2>
<div class="flex flex-col sm:flex-row gap-6">
<button class="bg-primary-container text-on-primary-fixed font-bold py-4 px-10 rounded-xl hover:shadow-[0_0_24px_rgba(255,107,44,0.3)] transition-all">Book a Free Tour</button>
<button class="border border-outline-variant text-on-surface font-bold py-4 px-10 rounded-xl hover:bg-white/5 transition-all">View All Plans</button>
</div>
</div>
</section>
</main>
<!-- Footer -->
<footer class="bg-[#0e0e13] w-full py-12 px-8 border-t border-white/10 font-inter text-sm tracking-wide">
<div class="grid grid-cols-2 md:grid-cols-4 gap-8 max-w-7xl mx-auto mb-12">
<div class="col-span-2 md:col-span-1">
<span class="font-lexend font-extrabold text-white uppercase text-xl mb-4 block tracking-tighter">Obsidian Arena</span>
<p class="text-slate-500 max-w-[200px] leading-relaxed">The pinnacle of technical fitness training in an obsidian-dark atmosphere.</p>
</div>
<div>
<h5 class="text-[#ffb59a] font-bold mb-4 uppercase tracking-widest text-xs">Explore</h5>
<ul class="space-y-2 text-slate-500">
<li><a class="hover:text-[#d2bbff] transition-colors" href="#">Home</a></li>
<li><a class="hover:text-[#d2bbff] transition-colors" href="#">Plans</a></li>
<li><a class="hover:text-[#d2bbff] transition-colors" href="#">Classes</a></li>
<li><a class="hover:text-[#d2bbff] transition-colors" href="#">Trainers</a></li>
</ul>
</div>
<div>
<h5 class="text-[#ffb59a] font-bold mb-4 uppercase tracking-widest text-xs">Support</h5>
<ul class="space-y-2 text-slate-500">
<li><a class="hover:text-[#d2bbff] transition-colors" href="#">About</a></li>
<li><a class="hover:text-[#d2bbff] transition-colors" href="#">Contact</a></li>
<li><a class="hover:text-[#d2bbff] transition-colors" href="#">Privacy Policy</a></li>
<li><a class="hover:text-[#d2bbff] transition-colors" href="#">Terms of Service</a></li>
</ul>
</div>
<div>
<h5 class="text-[#ffb59a] font-bold mb-4 uppercase tracking-widest text-xs">Social</h5>
<div class="flex gap-4">
<div class="w-10 h-10 rounded-full bg-white/5 flex items-center justify-center hover:bg-primary-container transition-colors cursor-pointer">
<span class="material-symbols-outlined text-white text-lg" data-icon="share">share</span>
</div>
<div class="w-10 h-10 rounded-full bg-white/5 flex items-center justify-center hover:bg-primary-container transition-colors cursor-pointer">
<span class="material-symbols-outlined text-white text-lg" data-icon="chat">chat</span>
</div>
</div>
</div>
</div>
<div class="max-w-7xl mx-auto pt-8 border-t border-white/5 flex flex-col md:flex-row justify-between items-center gap-4 text-slate-600 text-xs">
<span>© 2024 Obsidian Arena. Engineering Human Performance.</span>
<div class="flex gap-6">
<span>Obsidian Core Tech</span>
<span>California, USA</span>
</div>
</div>
</footer>
</body></html>


6. Brand: Break & Build — a premium modern gym.
Style: Dark mode, cinematic, luxury fitness brand aesthetic.
Fonts: Outfit (headings, bold), Inter (body text).
Color palette: Background #0A0A0F (deep dark), Cards #111118, Cards Hover #1A1A24, Elevated #16161F, Surface #1E1E2A, Text Primary #F5F5F7, Text Secondary #A1A1AA, Text Muted #71717A, Primary Orange #FF6B2C, Secondary Purple #7C3AED, Accent Green #06D6A0, Danger Red #FF4757.
Gradient: Orange-to-purple linear gradient used on hero text, CTA buttons, and featured badges.
Shadows: Deep black drop shadows on cards, orange glow on hover for primary elements.
Border radius: 12px for cards, 24px for pricing cards, full pill for buttons.
Style notes: Glassmorphism navbar with blur backdrop, smooth hover transitions (cards lift 4px), staggered fade-in animations on scroll. The website is a multi-page scrollable site with fixed top navigation.

Design a premium dark-mode gym website CONTACT US page for "Break & Build" gym. Multi-section scrollable website page, NOT a poster.

TOP NAVIGATION BAR (same fixed glassmorphism navbar):
Brand icon + "Break & Build" | Home, Plans, Classes, Trainers, About, Contact (active) | "Login" gradient pill.

SECTION 1 — PAGE HEADER (dark with orange glow):
Heading: "Get in Touch" with "Touch" in gradient.
Subtitle: "Have questions? Want to schedule a visit? We'd love to hear from you."

SECTION 2 — FORM + INFO (2-column layout):

LEFT COLUMN — CONTACT FORM:
Subheading: "Send Us a Message" in bold white Outfit.
Form fields (dark input backgrounds #16161F, subtle border, rounded 12px, focus state has orange border with orange glow):
Label: "Full Name *" / Input placeholder: "Your name"
Label: "Email *" / Input placeholder: "you@example.com"
Label: "Phone *" / Input placeholder: "+91 98765 43210"
Label: "Message *" / Textarea placeholder: "Tell us how we can help..."
"Send Message →" full-width orange-to-purple gradient pill button below the form.

RIGHT COLUMN — VISIT INFO:
Subheading: "Visit Us" in bold white Outfit.
Four stacked info cards:
Card 1: 📍 icon, "Address", "123 Fitness Street, Gym City\nYour State, India — 600001"
Card 2: 📞 icon, "Phone", "+91 98765 43210\n+91 98765 43211"
Card 3: 🕐 icon, "Working Hours", "Monday – Sunday\n5:00 AM – 11:00 PM"
Card 4: 📧 icon, "Email", "hello@breakandbuild.com\nsupport@breakandbuild.com"
Each card: dark bg, icon in orange-tinted square, rounded 16px, border.

SECTION 3 — MAP PLACEHOLDER (full-width dark section):
Heading: "Find Us" centered.
Large dark placeholder rectangle with subtle border, rounded 16px, showing a muted map pin icon 📍 in center, "Map loading..." in muted text.

BOTTOM — FOOTER (same 4-column layout):
Brand, Quick Links, Members, Contact + copyright bar.

Make this a fully scrollable multi-section website page.

<!DOCTYPE html>

<html class="dark" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>Contact Us | THE ARENA</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;700;900&amp;family=Inter:wght@400;500;600&amp;family=Outfit:wght@600;700;900&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<script id="tailwind-config">
      tailwind.config = {
        darkMode: "class",
        theme: {
          extend: {
            colors: {
              "surface-container-low": "#1b1b20",
              "tertiary-fixed": "#54fdc4",
              "tertiary": "#27e0a9",
              "primary-fixed": "#ffdbcf",
              "on-primary-fixed-variant": "#802900",
              "on-tertiary-container": "#003928",
              "on-secondary-fixed-variant": "#5a00c6",
              "tertiary-container": "#00ae81",
              "inverse-primary": "#a83900",
              "on-primary-container": "#5c1c00",
              "error-container": "#93000a",
              "surface-container-highest": "#35343a",
              "on-primary": "#5b1b00",
              "secondary-fixed": "#eaddff",
              "on-tertiary-fixed": "#002116",
              "on-background": "#e4e1e9",
              "primary-container": "#ff6b2c",
              "on-secondary-container": "#c9aeff",
              "surface-dim": "#131318",
              "on-surface-variant": "#e2bfb3",
              "secondary-container": "#6001d1",
              "surface-bright": "#39383e",
              "on-tertiary-fixed-variant": "#00513b",
              "inverse-surface": "#e4e1e9",
              "surface-container-high": "#2a292f",
              "on-primary-fixed": "#380d00",
              "on-error-container": "#ffdad6",
              "error": "#ffb4ab",
              "on-surface": "#e4e1e9",
              "primary-fixed-dim": "#ffb59a",
              "on-tertiary": "#003827",
              "inverse-on-surface": "#303036",
              "surface-container": "#1f1f25",
              "on-secondary": "#3f008e",
              "tertiary-fixed-dim": "#27e0a9",
              "primary": "#ffb59a",
              "surface-variant": "#35343a",
              "surface-tint": "#ffb59a",
              "on-error": "#690005",
              "secondary-fixed-dim": "#d2bbff",
              "surface-container-lowest": "#0e0e13",
              "outline-variant": "#594139",
              "outline": "#a98a7f",
              "secondary": "#d2bbff",
              "surface": "#131318",
              "on-secondary-fixed": "#25005a",
              "background": "#131318"
            },
            fontFamily: {
              "headline": ["Lexend"],
              "body": ["Inter"],
              "label": ["Inter"],
              "outfit": ["Outfit"]
            },
            borderRadius: {"DEFAULT": "0.125rem", "lg": "0.25rem", "xl": "0.5rem", "full": "0.75rem"},
          },
        },
      }
    </script>
<style>
      .material-symbols-outlined {
        font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
      }
      .text-gradient-primary {
        background: linear-gradient(to right, #ff6b2c, #6001d1);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
      }
      .bg-gradient-primary {
        background: linear-gradient(135deg, #ff6b2c 0%, #6001d1 100%);
      }
      body {
        background-color: #0e0e13;
        color: #e4e1e9;
        font-family: 'Inter', sans-serif;
      }
    </style>
<style>
    body {
      min-height: max(884px, 100dvh);
    }
  </style>
  </head>
<body class="selection:bg-primary-container selection:text-white">
<!-- TopAppBar -->
<header class="bg-neutral-900/60 dark:bg-neutral-950/60 backdrop-blur-xl fixed top-0 w-full z-50 shadow-[0_0_24px_rgba(255,107,44,0.04)]">
<div class="flex justify-between items-center px-8 py-4 w-full max-w-none">
<div class="flex items-center gap-3">
<span class="material-symbols-outlined text-orange-500 text-3xl" data-icon="fitness_center">fitness_center</span>
<span class="text-2xl font-black tracking-tighter text-orange-500 italic dark:text-orange-400 font-['Lexend'] uppercase">THE ARENA</span>
</div>
<nav class="hidden md:flex items-center gap-8">
<a class="text-neutral-400 dark:text-neutral-500 hover:text-white transition-colors font-['Lexend'] font-black tracking-tighter uppercase" href="#">Home</a>
<a class="text-neutral-400 dark:text-neutral-500 hover:text-white transition-colors font-['Lexend'] font-black tracking-tighter uppercase" href="#">Classes</a>
<a class="text-neutral-400 dark:text-neutral-500 hover:text-white transition-colors font-['Lexend'] font-black tracking-tighter uppercase" href="#">Trainers</a>
<a class="text-orange-500 dark:text-orange-400 font-bold border-b-2 border-orange-500 font-['Lexend'] tracking-tighter uppercase" href="#">Contact</a>
</nav>
<button class="bg-orange-500 text-on-primary-fixed font-['Lexend'] font-black tracking-tighter uppercase px-6 py-2 rounded-xl active:scale-95 duration-200 ease-in-out">
                LOGIN
            </button>
</div>
</header>
<main class="pt-24">
<!-- SECTION 1: PAGE HEADER -->
<section class="relative py-24 px-8 overflow-hidden">
<div class="absolute top-0 left-1/2 -translate-x-1/2 w-full h-full bg-[radial-gradient(circle_at_50%_-20%,rgba(255,107,44,0.15),transparent_70%)] pointer-events-none"></div>
<div class="max-w-7xl mx-auto text-center relative z-10">
<h1 class="font-['Lexend'] font-black text-6xl md:text-8xl tracking-tighter uppercase mb-6 leading-none">
                    Get in <span class="text-gradient-primary">Touch</span>
</h1>
<p class="text-neutral-400 text-lg md:text-xl max-w-2xl mx-auto font-body">
                    Have questions? Want to schedule a visit? We'd love to hear from you. Experience the fusion of "Break" and "Build" in our obsidian sanctuary.
                </p>
</div>
</section>
<!-- SECTION 2: FORM + INFO -->
<section class="py-12 px-8 max-w-7xl mx-auto">
<div class="grid grid-cols-1 lg:grid-cols-2 gap-16">
<!-- LEFT COLUMN: CONTACT FORM -->
<div class="space-y-8">
<h2 class="font-outfit text-3xl font-bold text-white tracking-tight">Send Us a Message</h2>
<form class="space-y-6">
<div class="space-y-2">
<label class="block text-xs font-semibold text-neutral-500 uppercase tracking-widest font-label">Full Name *</label>
<input class="w-full bg-[#16161F] border border-neutral-800 rounded-xl px-4 py-4 text-white placeholder-neutral-600 focus:outline-none focus:border-orange-500 focus:ring-1 focus:ring-orange-500 transition-all duration-300" placeholder="Your name" type="text"/>
</div>
<div class="grid grid-cols-1 md:grid-cols-2 gap-6">
<div class="space-y-2">
<label class="block text-xs font-semibold text-neutral-500 uppercase tracking-widest font-label">Email *</label>
<input class="w-full bg-[#16161F] border border-neutral-800 rounded-xl px-4 py-4 text-white placeholder-neutral-600 focus:outline-none focus:border-orange-500 focus:ring-1 focus:ring-orange-500 transition-all duration-300" placeholder="you@example.com" type="email"/>
</div>
<div class="space-y-2">
<label class="block text-xs font-semibold text-neutral-500 uppercase tracking-widest font-label">Phone *</label>
<input class="w-full bg-[#16161F] border border-neutral-800 rounded-xl px-4 py-4 text-white placeholder-neutral-600 focus:outline-none focus:border-orange-500 focus:ring-1 focus:ring-orange-500 transition-all duration-300" placeholder="+91 98765 43210" type="tel"/>
</div>
</div>
<div class="space-y-2">
<label class="block text-xs font-semibold text-neutral-500 uppercase tracking-widest font-label">Message *</label>
<textarea class="w-full bg-[#16161F] border border-neutral-800 rounded-xl px-4 py-4 text-white placeholder-neutral-600 focus:outline-none focus:border-orange-500 focus:ring-1 focus:ring-orange-500 transition-all duration-300 resize-none" placeholder="Tell us how we can help..." rows="5"></textarea>
</div>
<button class="w-full bg-gradient-primary text-white font-['Lexend'] font-black tracking-tighter uppercase py-5 rounded-full hover:scale-[1.02] active:scale-95 transition-all duration-300 flex items-center justify-center gap-2 group" type="submit">
                            Send Message
                            <span class="material-symbols-outlined group-hover:translate-x-1 transition-transform" data-icon="arrow_forward">arrow_forward</span>
</button>
</form>
</div>
<!-- RIGHT COLUMN: VISIT INFO -->
<div class="space-y-8">
<h2 class="font-outfit text-3xl font-bold text-white tracking-tight">Visit Us</h2>
<div class="grid grid-cols-1 gap-6">
<!-- Card 1 -->
<div class="bg-[#111118] p-6 rounded-2xl border border-neutral-800/50 flex items-start gap-5 hover:bg-neutral-900/50 transition-colors">
<div class="bg-orange-500/10 p-3 rounded-xl">
<span class="material-symbols-outlined text-orange-500" data-icon="location_on">location_on</span>
</div>
<div>
<h3 class="font-outfit text-white font-bold text-lg mb-1">Address</h3>
<p class="text-neutral-400 text-sm leading-relaxed">123 Fitness Street, Gym City, Your State, India — 600001</p>
</div>
</div>
<!-- Card 2 -->
<div class="bg-[#111118] p-6 rounded-2xl border border-neutral-800/50 flex items-start gap-5 hover:bg-neutral-900/50 transition-colors">
<div class="bg-orange-500/10 p-3 rounded-xl">
<span class="material-symbols-outlined text-orange-500" data-icon="call">call</span>
</div>
<div>
<h3 class="font-outfit text-white font-bold text-lg mb-1">Phone</h3>
<p class="text-neutral-400 text-sm leading-relaxed">+91 98765 43210, +91 98765 43211</p>
</div>
</div>
<!-- Card 3 -->
<div class="bg-[#111118] p-6 rounded-2xl border border-neutral-800/50 flex items-start gap-5 hover:bg-neutral-900/50 transition-colors">
<div class="bg-orange-500/10 p-3 rounded-xl">
<span class="material-symbols-outlined text-orange-500" data-icon="schedule">schedule</span>
</div>
<div>
<h3 class="font-outfit text-white font-bold text-lg mb-1">Working Hours</h3>
<p class="text-neutral-400 text-sm leading-relaxed">Monday – Sunday, 5:00 AM – 11:00 PM</p>
</div>
</div>
<!-- Card 4 -->
<div class="bg-[#111118] p-6 rounded-2xl border border-neutral-800/50 flex items-start gap-5 hover:bg-neutral-900/50 transition-colors">
<div class="bg-orange-500/10 p-3 rounded-xl">
<span class="material-symbols-outlined text-orange-500" data-icon="mail">mail</span>
</div>
<div>
<h3 class="font-outfit text-white font-bold text-lg mb-1">Email</h3>
<p class="text-neutral-400 text-sm leading-relaxed">hello@breakandbuild.com, support@breakandbuild.com</p>
</div>
</div>
</div>
</div>
</div>
</section>
<!-- SECTION 3: MAP PLACEHOLDER -->
<section class="py-24 px-8 bg-surface-container-lowest">
<div class="max-w-7xl mx-auto space-y-8">
<div class="text-center">
<h2 class="font-['Lexend'] font-black text-4xl uppercase tracking-tighter mb-4">Find Us</h2>
<div class="h-1 w-20 bg-orange-500 mx-auto"></div>
</div>
<div class="relative w-full h-[500px] bg-neutral-900 rounded-2xl border border-neutral-800 overflow-hidden flex items-center justify-center group">
<!-- Subtle background aesthetic for map -->
<div class="absolute inset-0 opacity-20 pointer-events-none">
<img class="w-full h-full object-cover filter grayscale contrast-125" data-alt="muted dark topographical map texture with high contrast and deep shadows representing an urban landscape" data-location="Mumbai, India" src="https://lh3.googleusercontent.com/aida-public/AB6AXuCXaepLsi0AlTxzahhbT0opHAt_1MhcS3tR7qYe47bS8NnVX_bEH6c7JyXZci-V2_L4AZLXOLnZz4rNYUxH2qCpRnYL6f257jfUpIuJPlVe3PR_ZKC0Pk_lvz2WYaBQ--SD4y5bMrGLF1qbZKwjDd3-rD7A-JzhhhBydBQKBGHcnKUK7nmVDOy_6Xk7TfzrBkKGXbw__BdMR0cTcPNvPk2ayptIJZDKRS8p8J2nQ68qoVpSNZOlM6RQ_d7Fy9Jyw6OhsVo4DJ5NxOE"/>
</div>
<div class="relative z-10 flex flex-col items-center gap-4 text-center">
<div class="w-16 h-16 bg-orange-500/20 rounded-full flex items-center justify-center animate-pulse">
<span class="material-symbols-outlined text-orange-500 text-4xl" data-icon="location_on" style="font-variation-settings: 'FILL' 1;">location_on</span>
</div>
<div class="space-y-1">
<p class="text-white font-outfit font-bold text-xl uppercase tracking-widest">Map loading...</p>
<p class="text-neutral-500 font-label text-sm uppercase">Break &amp; Build Headquarters — Gym City</p>
</div>
</div>
<!-- Decorative elements -->
<div class="absolute bottom-8 right-8 bg-black/80 backdrop-blur-md px-6 py-4 rounded-xl border border-white/5">
<p class="text-xs text-neutral-400 uppercase tracking-widest font-bold">Interactive Navigation Coming Soon</p>
</div>
</div>
</div>
</section>
</main>
<!-- Footer -->
<footer class="bg-neutral-950 dark:bg-black w-full pt-20 pb-10 border-t border-neutral-800/30">
<div class="grid grid-cols-1 md:grid-cols-4 gap-12 px-10 max-w-7xl mx-auto">
<!-- Brand Column -->
<div class="space-y-6">
<div class="font-['Lexend'] font-black text-xl text-white uppercase italic">THE ARENA</div>
<p class="text-neutral-500 text-sm leading-relaxed font-['Inter']">
                    Engineered for high performance. The Obsidian Arena is where limits are tested and strength is forged.
                </p>
<div class="flex gap-4">
<div class="w-8 h-8 rounded-lg border border-neutral-800 flex items-center justify-center hover:border-orange-500 transition-colors cursor-pointer">
<span class="material-symbols-outlined text-sm" data-icon="share">share</span>
</div>
<div class="w-8 h-8 rounded-lg border border-neutral-800 flex items-center justify-center hover:border-orange-500 transition-colors cursor-pointer">
<span class="material-symbols-outlined text-sm" data-icon="star">star</span>
</div>
</div>
</div>
<!-- Links 1 -->
<div class="space-y-4">
<h4 class="text-white font-bold text-sm uppercase tracking-widest">Explore</h4>
<nav class="flex flex-col gap-3">
<a class="text-neutral-500 hover:text-orange-400 transition-colors hover:translate-x-1 duration-200 text-sm" href="#">Home</a>
<a class="text-neutral-500 hover:text-orange-400 transition-colors hover:translate-x-1 duration-200 text-sm" href="#">Plans</a>
<a class="text-neutral-500 hover:text-orange-400 transition-colors hover:translate-x-1 duration-200 text-sm" href="#">Classes</a>
<a class="text-neutral-500 hover:text-orange-400 transition-colors hover:translate-x-1 duration-200 text-sm" href="#">Trainers</a>
</nav>
</div>
<!-- Links 2 -->
<div class="space-y-4">
<h4 class="text-white font-bold text-sm uppercase tracking-widest">Account</h4>
<nav class="flex flex-col gap-3">
<a class="text-neutral-500 hover:text-orange-400 transition-colors hover:translate-x-1 duration-200 text-sm" href="#">Membership Portal</a>
<a class="text-neutral-500 hover:text-orange-400 transition-colors hover:translate-x-1 duration-200 text-sm" href="#">Workout Tracking</a>
<a class="text-neutral-500 hover:text-orange-400 transition-colors hover:translate-x-1 duration-200 text-sm" href="#">Support</a>
<a class="text-neutral-500 hover:text-orange-400 transition-colors hover:translate-x-1 duration-200 text-sm" href="#">Find a Gym</a>
</nav>
</div>
<!-- Links 3 -->
<div class="space-y-4">
<h4 class="text-white font-bold text-sm uppercase tracking-widest">Legal</h4>
<nav class="flex flex-col gap-3">
<a class="text-neutral-500 hover:text-orange-400 transition-colors hover:translate-x-1 duration-200 text-sm" href="#">Privacy Policy</a>
<a class="text-neutral-500 hover:text-orange-400 transition-colors hover:translate-x-1 duration-200 text-sm" href="#">Terms of Service</a>
<a class="text-neutral-500 hover:text-orange-400 transition-colors hover:translate-x-1 duration-200 text-sm" href="#">About</a>
<a class="text-neutral-500 hover:text-orange-400 transition-colors hover:translate-x-1 duration-200 text-sm" href="#">Contact</a>
</nav>
</div>
</div>
<div class="mt-20 pt-8 border-t border-neutral-800/20 text-center">
<p class="text-neutral-600 text-[10px] tracking-[0.2em] font-['Inter'] uppercase">© 2024 THE ARENA. ENGINEERED FOR PERFORMANCE.</p>
</div>
</footer>
</body></html>


7. Brand: Break & Build — a premium modern gym.
Style: Dark mode, cinematic, luxury fitness brand aesthetic.
Fonts: Outfit (headings, bold), Inter (body text).
Color palette: Background #0A0A0F (deep dark), Cards #111118, Cards Hover #1A1A24, Elevated #16161F, Surface #1E1E2A, Text Primary #F5F5F7, Text Secondary #A1A1AA, Text Muted #71717A, Primary Orange #FF6B2C, Secondary Purple #7C3AED, Accent Green #06D6A0, Danger Red #FF4757.
Gradient: Orange-to-purple linear gradient used on hero text, CTA buttons, and featured badges.
Shadows: Deep black drop shadows on cards, orange glow on hover for primary elements.
Border radius: 12px for cards, 24px for pricing cards, full pill for buttons.
Style notes: Glassmorphism navbar with blur backdrop, smooth hover transitions (cards lift 4px), staggered fade-in animations on scroll. The website is a multi-page scrollable site with fixed top navigation.

Design a premium dark-mode gym MEMBER PORTAL DASHBOARD page for "Break & Build" gym. This is a logged-in member's personal dashboard, a multi-section website page with a sidebar layout, NOT a poster.

TOP NAVIGATION BAR (same fixed glassmorphism navbar):
Brand icon + "Break & Build" | Home, Plans, Classes, Trainers, About, Contact | "My Portal" gradient pill (logged in state).

MAIN LAYOUT — SIDEBAR + CONTENT (side by side, full height below navbar):

LEFT SIDEBAR (260px wide, dark card background #111118, right border):
Top: User avatar circle (80px, orange-to-purple gradient background with 👤 emoji in center).
Name: "Arjun Mehta" in bold white Outfit below avatar.
Plan: "Pro Plan — Monthly" in muted gray.
Navigation menu:
📊 Dashboard (active — orange background tint, orange text)
✅ Check-in History
💳 Payments
Each nav item: 48px height, rounded 8px, hover lightens.

RIGHT — MAIN CONTENT AREA (remaining width, padding 32px):

Greeting: "Welcome back! 👋" in bold white Outfit (29px).

ROW OF 4 STAT CARDS:
Card 1: "Membership Status" label (muted gray, 14px), "Active" in large green bold Outfit (32px).
Card 2: "Days Remaining" label, "23" in large white bold Outfit.
Card 3: "Total Check-ins" label, "147" in large white bold.
Card 4: "This Month" label, "12" in large white bold.
Each card: dark elevated bg (#16161F), border, rounded 12px, padding 24px.

TWO COLUMNS BELOW STATS:

LEFT (50%) — BODY PROGRESS CARD:
Dark card bg, border, rounded 16px, padding 24px.
Heading: "📏 Body Progress" in bold white.
Grid showing latest measurements:
"Weight" label (muted) / "78.5 kg" (bold white)
"Body Fat" label / "18.2%" (bold white)
"BMI" label / "24.1" (bold white)

RIGHT (50%) — RECENT CHECK-INS CARD:
Dark card bg, border, rounded 16px, padding 24px.
Heading: "📋 Recent Check-ins" in bold white.
5 rows of recent check-ins:
"✅ Sat, Mar 28 — 6:15 AM — Biometric — 1h 45m"
"✅ Fri, Mar 27 — 7:00 AM — RFID — 2h 10m"
"✅ Thu, Mar 26 — 6:30 AM — Biometric — 1h 30m"
"✅ Wed, Mar 25 — 5:45 AM — Manual — 2h 00m"
"✅ Tue, Mar 24 — 7:15 AM — QR Code — 1h 55m"
Each row has a subtle divider line below.

BOTTOM — RENEWAL CTA CARD:
Full-width dark card, centered text: "Need to Renew?" in bold white.
"View Plans & Renew →" gradient pill button, centered.

BOTTOM — FOOTER (same 4-column layout):
Brand, Quick Links, Members, Contact + copyright bar.

Make this a fully scrollable multi-section website page with sidebar + content layout.

<!DOCTYPE html>

<html class="dark" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>THE OBSIDIAN ARENA | Member Portal</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;700;800;900&amp;family=Inter:wght@400;500;600&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<script id="tailwind-config">
      tailwind.config = {
        darkMode: "class",
        theme: {
          extend: {
            colors: {
              "tertiary-fixed": "#54fdc4",
              "outline": "#a98a7f",
              "on-surface-variant": "#e2bfb3",
              "on-secondary-fixed": "#25005a",
              "error-container": "#93000a",
              "error": "#ffb4ab",
              "secondary-container": "#6001d1",
              "surface-container-lowest": "#0e0e13",
              "surface-container": "#1f1f25",
              "on-tertiary-fixed": "#002116",
              "surface-container-low": "#1b1b20",
              "surface": "#131318",
              "on-secondary": "#3f008e",
              "inverse-primary": "#a83900",
              "on-secondary-container": "#c9aeff",
              "on-primary": "#5b1b00",
              "on-error-container": "#ffdad6",
              "on-primary-fixed-variant": "#802900",
              "secondary": "#d2bbff",
              "surface-bright": "#39383e",
              "surface-variant": "#35343a",
              "on-tertiary": "#003827",
              "surface-dim": "#131318",
              "inverse-surface": "#e4e1e9",
              "inverse-on-surface": "#303036",
              "primary": "#ffb59a",
              "on-tertiary-fixed-variant": "#00513b",
              "primary-container": "#ff6b2c",
              "tertiary": "#27e0a9",
              "surface-container-high": "#2a292f",
              "tertiary-container": "#00ae81",
              "on-background": "#e4e1e9",
              "on-error": "#690005",
              "on-surface": "#e4e1e9",
              "surface-tint": "#ffb59a",
              "background": "#131318",
              "primary-fixed": "#ffdbcf",
              "on-secondary-fixed-variant": "#5a00c6",
              "tertiary-fixed-dim": "#27e0a9",
              "on-primary-fixed": "#380d00",
              "surface-container-highest": "#35343a",
              "secondary-fixed": "#eaddff",
              "outline-variant": "#594139",
              "primary-fixed-dim": "#ffb59a",
              "on-primary-container": "#5c1c00",
              "secondary-fixed-dim": "#d2bbff",
              "on-tertiary-container": "#003928"
            },
            fontFamily: {
              "headline": ["Lexend"],
              "body": ["Inter"],
              "label": ["Inter"]
            },
            borderRadius: {"DEFAULT": "0.125rem", "lg": "0.25rem", "xl": "0.5rem", "full": "0.75rem"},
          },
        },
      }
    </script>
<style>
        .material-symbols-outlined {
            font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
        }
        .glass-panel {
            background: rgba(27, 27, 32, 0.7);
            backdrop-filter: blur(12px);
        }
        .tonal-shift {
            background: linear-gradient(180deg, rgba(255,107,44,0.03) 0%, rgba(19,19,24,1) 100%);
        }
    </style>
<style>
    body {
      min-height: max(884px, 100dvh);
    }
  </style>
  </head>
<body class="bg-surface-container-lowest text-on-surface font-body selection:bg-primary-container selection:text-on-primary-container">
<!-- TopAppBar -->
<nav class="fixed top-0 w-full z-50 bg-zinc-900/60 backdrop-blur-xl flex justify-between items-center px-6 py-4 w-full shadow-[0_0_20px_rgba(255,107,44,0.04)]">
<div class="flex items-center gap-4">
<span class="material-symbols-outlined text-orange-500 text-2xl" data-icon="menu">menu</span>
<span class="font-headline font-black tracking-tighter uppercase text-2xl italic text-orange-500">THE OBSIDIAN ARENA</span>
</div>
<div class="flex items-center gap-6">
<button class="hidden md:block font-inter text-[10px] uppercase tracking-[0.2em] font-medium text-zinc-400 hover:text-white transition-all">Support</button>
<button class="bg-gradient-to-r from-primary-container to-secondary-container text-on-primary px-6 py-2 rounded-full font-headline font-black tracking-tighter uppercase text-sm active:scale-95 duration-200 shadow-lg shadow-primary-container/20">
                My Portal
            </button>
</div>
</nav>
<!-- NavigationDrawer (Sidebar) -->
<aside class="fixed left-0 top-0 h-full z-40 hidden md:flex flex-col bg-zinc-950 h-screen w-72 border-r border-zinc-800/50 pt-24">
<div class="px-8 mb-12">
<div class="flex items-center gap-4">
<div class="w-14 h-14 rounded-xl bg-gradient-to-br from-primary-container to-secondary-container flex items-center justify-center text-3xl shadow-inner border border-white/10 overflow-hidden">
<img alt="Arjun Mehta" class="w-full h-full object-cover" data-alt="close up professional headshot of a athletic man with sharp features against a dark atmospheric gym background with soft orange rim lighting" src="https://lh3.googleusercontent.com/aida-public/AB6AXuC-l820S-Zj2qlCxe8fNLoYlqSYznTNnkUi_XzjNGHdb6awVkfD2IR4EBTzKwD_GCRXY_Rmyu4fUe7dDAQyYEAYTith5q_kgqUAk64Gx4TMx6vTBwolO4MjLY0PI27ZWot6-gdrVB-d0y60okP7Qsc6XszuOn-mEsGdLqTZKannugwzVwRorp5fPuFqoCoUlw3mdrVmZER3U4addMaCCX2QpQbu2KrPwFahGO3bAATOiAuiML4_C3UQmx3qMvwxrsWTF9GzVSEF2h8"/>
</div>
<div>
<h3 class="font-headline font-bold text-on-surface leading-tight">Arjun Mehta</h3>
<p class="text-[10px] uppercase tracking-widest text-zinc-500 font-bold">Pro Plan — Monthly</p>
<div class="mt-1 inline-flex items-center px-2 py-0.5 rounded-full bg-tertiary/10 text-tertiary text-[9px] font-black uppercase tracking-tighter">Rank #12</div>
</div>
</div>
</div>
<nav class="flex flex-col gap-1 px-4">
<a class="flex items-center gap-4 bg-zinc-900 text-orange-400 border-l-4 border-orange-500 px-6 py-4 transition-all duration-300" href="#">
<span class="material-symbols-outlined" data-icon="monitoring" style="font-variation-settings: 'FILL' 1;">monitoring</span>
<span class="font-headline font-bold uppercase tracking-widest text-xs">Performance</span>
</a>
<a class="flex items-center gap-4 text-zinc-500 px-6 py-4 hover:bg-zinc-900/50 hover:text-zinc-200 transition-colors duration-200" href="#">
<span class="material-symbols-outlined" data-icon="fitness_center">fitness_center</span>
<span class="font-headline font-bold uppercase tracking-widest text-xs">Workouts</span>
</a>
<a class="flex items-center gap-4 text-zinc-500 px-6 py-4 hover:bg-zinc-900/50 hover:text-zinc-200 transition-colors duration-200" href="#">
<span class="material-symbols-outlined" data-icon="history">history</span>
<span class="font-headline font-bold uppercase tracking-widest text-xs">Check-ins</span>
</a>
<a class="flex items-center gap-4 text-zinc-500 px-6 py-4 hover:bg-zinc-900/50 hover:text-zinc-200 transition-colors duration-200" href="#">
<span class="material-symbols-outlined" data-icon="payments">payments</span>
<span class="font-headline font-bold uppercase tracking-widest text-xs">Payments</span>
</a>
<div class="my-4 border-t border-zinc-900 mx-6"></div>
<a class="flex items-center gap-4 text-zinc-500 px-6 py-4 hover:bg-zinc-900/50 hover:text-zinc-200 transition-colors duration-200" href="#">
<span class="material-symbols-outlined" data-icon="settings">settings</span>
<span class="font-headline font-bold uppercase tracking-widest text-xs">Settings</span>
</a>
</nav>
</aside>
<!-- Main Content Canvas -->
<main class="md:ml-72 pt-28 pb-12 px-6 md:px-12 tonal-shift min-h-screen">
<!-- Hero Header -->
<header class="mb-12">
<h1 class="font-headline font-black text-5xl md:text-6xl text-on-surface tracking-tighter leading-none mb-2">Welcome back! 👋</h1>
<p class="text-zinc-500 font-medium tracking-wide uppercase text-sm">Arjun, your current streak is <span class="text-primary">8 days</span></p>
</header>
<!-- Stats Bento Grid -->
<section class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-12">
<div class="bg-[#16161F] border border-zinc-800/50 p-6 rounded-xl hover:border-primary/30 transition-all duration-300">
<p class="text-[10px] uppercase tracking-[0.2em] font-bold text-zinc-500 mb-2">Membership Status</p>
<div class="flex items-end justify-between">
<span class="text-tertiary font-headline font-black text-2xl uppercase italic">Active</span>
<span class="material-symbols-outlined text-tertiary/40" data-icon="verified">verified</span>
</div>
</div>
<div class="bg-[#16161F] border border-zinc-800/50 p-6 rounded-xl hover:border-primary/30 transition-all duration-300">
<p class="text-[10px] uppercase tracking-[0.2em] font-bold text-zinc-500 mb-2">Days Remaining</p>
<div class="flex items-end justify-between">
<span class="text-on-surface font-headline font-black text-3xl">23</span>
<span class="material-symbols-outlined text-zinc-700" data-icon="calendar_today">calendar_today</span>
</div>
</div>
<div class="bg-[#16161F] border border-zinc-800/50 p-6 rounded-xl hover:border-primary/30 transition-all duration-300">
<p class="text-[10px] uppercase tracking-[0.2em] font-bold text-zinc-500 mb-2">Total Check-ins</p>
<div class="flex items-end justify-between">
<span class="text-on-surface font-headline font-black text-3xl">147</span>
<span class="material-symbols-outlined text-zinc-700" data-icon="event_available">event_available</span>
</div>
</div>
<div class="bg-[#16161F] border border-zinc-800/50 p-6 rounded-xl hover:border-primary/30 transition-all duration-300">
<p class="text-[10px] uppercase tracking-[0.2em] font-bold text-zinc-500 mb-2">This Month</p>
<div class="flex items-end justify-between">
<span class="text-primary font-headline font-black text-3xl">12</span>
<span class="material-symbols-outlined text-primary/40" data-icon="trending_up">trending_up</span>
</div>
</div>
</section>
<div class="grid grid-cols-1 lg:grid-cols-12 gap-8">
<!-- Body Progress -->
<div class="lg:col-span-5 flex flex-col gap-8">
<div class="bg-[#111118] p-8 rounded-xl border border-zinc-800/30 relative overflow-hidden group">
<div class="absolute top-0 right-0 w-32 h-32 bg-primary/5 blur-3xl rounded-full -mr-16 -mt-16 group-hover:bg-primary/10 transition-colors"></div>
<div class="flex items-center gap-3 mb-8">
<span class="material-symbols-outlined text-primary" data-icon="straighten">straighten</span>
<h2 class="font-headline font-black text-xl uppercase tracking-widest text-on-surface">Body Progress</h2>
</div>
<div class="grid grid-cols-1 gap-6">
<div class="flex justify-between items-center bg-zinc-950/50 p-4 rounded-lg">
<span class="text-xs uppercase tracking-widest text-zinc-500 font-bold">Weight</span>
<span class="font-headline font-black text-2xl text-on-surface">78.5 <span class="text-xs text-zinc-600">KG</span></span>
</div>
<div class="flex justify-between items-center bg-zinc-950/50 p-4 rounded-lg">
<span class="text-xs uppercase tracking-widest text-zinc-500 font-bold">Body Fat</span>
<span class="font-headline font-black text-2xl text-on-surface">18.2 <span class="text-xs text-zinc-600">%</span></span>
</div>
<div class="flex justify-between items-center bg-zinc-950/50 p-4 rounded-lg">
<span class="text-xs uppercase tracking-widest text-zinc-500 font-bold">BMI Index</span>
<span class="font-headline font-black text-2xl text-on-surface">24.1 <span class="text-xs text-tertiary uppercase">Normal</span></span>
</div>
</div>
<button class="w-full mt-8 py-4 border border-zinc-800 text-[10px] font-black uppercase tracking-[0.3em] hover:bg-zinc-800 transition-all rounded-lg">Update Measurements</button>
</div>
<!-- Renewal CTA -->
<div class="bg-gradient-to-br from-zinc-900 to-zinc-950 p-8 rounded-xl border border-primary/10 flex flex-col md:flex-row items-center justify-between gap-6 relative overflow-hidden">
<div class="absolute inset-0 opacity-10" style="background-image: radial-gradient(circle at 2px 2px, rgba(255,255,255,0.05) 1px, transparent 0); background-size: 24px 24px;"></div>
<div>
<h3 class="font-headline font-black text-2xl uppercase italic text-on-surface mb-1">Need to Renew?</h3>
<p class="text-zinc-500 text-xs font-medium uppercase tracking-widest">Maintain your momentum and pro perks.</p>
</div>
<button class="bg-gradient-to-r from-primary-container to-secondary-container text-on-primary px-8 py-4 rounded-full font-headline font-black tracking-tighter uppercase text-sm whitespace-nowrap shadow-xl shadow-primary-container/20 hover:scale-105 transition-transform">
                        View Plans &amp; Renew →
                    </button>
</div>
</div>
<!-- Recent Check-ins -->
<div class="lg:col-span-7">
<div class="bg-[#111118] p-8 rounded-xl border border-zinc-800/30">
<div class="flex items-center justify-between mb-8">
<div class="flex items-center gap-3">
<span class="material-symbols-outlined text-secondary" data-icon="assignment">assignment</span>
<h2 class="font-headline font-black text-xl uppercase tracking-widest text-on-surface">Recent Check-ins</h2>
</div>
<button class="text-[10px] font-black uppercase tracking-widest text-zinc-500 hover:text-white transition-colors">View All</button>
</div>
<div class="space-y-1">
<!-- List Item 1 -->
<div class="flex items-center justify-between py-5 px-4 hover:bg-zinc-900/40 rounded-xl transition-all group">
<div class="flex items-center gap-6">
<div class="w-10 h-10 rounded-lg bg-zinc-900 flex items-center justify-center text-zinc-500 group-hover:text-primary transition-colors">
<span class="material-symbols-outlined" data-icon="fingerprint">fingerprint</span>
</div>
<div>
<h4 class="text-on-surface font-bold text-sm">Today, Oct 24</h4>
<p class="text-[10px] text-zinc-600 uppercase font-black tracking-widest">06:45 AM • Biometric</p>
</div>
</div>
<div class="text-right">
<span class="font-headline font-bold text-on-surface">1h 45m</span>
<p class="text-[10px] text-tertiary uppercase font-black tracking-widest">Completed</p>
</div>
</div>
<!-- List Item 2 -->
<div class="flex items-center justify-between py-5 px-4 hover:bg-zinc-900/40 rounded-xl transition-all group">
<div class="flex items-center gap-6">
<div class="w-10 h-10 rounded-lg bg-zinc-900 flex items-center justify-center text-zinc-500 group-hover:text-primary transition-colors">
<span class="material-symbols-outlined" data-icon="contactless">contactless</span>
</div>
<div>
<h4 class="text-on-surface font-bold text-sm">Yesterday, Oct 23</h4>
<p class="text-[10px] text-zinc-600 uppercase font-black tracking-widest">05:15 PM • RFID</p>
</div>
</div>
<div class="text-right">
<span class="font-headline font-bold text-on-surface">2h 10m</span>
<p class="text-[10px] text-tertiary uppercase font-black tracking-widest">Completed</p>
</div>
</div>
<!-- List Item 3 -->
<div class="flex items-center justify-between py-5 px-4 hover:bg-zinc-900/40 rounded-xl transition-all group">
<div class="flex items-center gap-6">
<div class="w-10 h-10 rounded-lg bg-zinc-900 flex items-center justify-center text-zinc-500 group-hover:text-primary transition-colors">
<span class="material-symbols-outlined" data-icon="qr_code_2">qr_code_2</span>
</div>
<div>
<h4 class="text-on-surface font-bold text-sm">Monday, Oct 21</h4>
<p class="text-[10px] text-zinc-600 uppercase font-black tracking-widest">07:00 AM • QR Code</p>
</div>
</div>
<div class="text-right">
<span class="font-headline font-bold text-on-surface">1h 20m</span>
<p class="text-[10px] text-tertiary uppercase font-black tracking-widest">Completed</p>
</div>
</div>
<!-- List Item 4 -->
<div class="flex items-center justify-between py-5 px-4 hover:bg-zinc-900/40 rounded-xl transition-all group">
<div class="flex items-center gap-6">
<div class="w-10 h-10 rounded-lg bg-zinc-900 flex items-center justify-center text-zinc-500 group-hover:text-primary transition-colors">
<span class="material-symbols-outlined" data-icon="edit_note">edit_note</span>
</div>
<div>
<h4 class="text-on-surface font-bold text-sm">Sunday, Oct 20</h4>
<p class="text-[10px] text-zinc-600 uppercase font-black tracking-widest">10:30 AM • Manual</p>
</div>
</div>
<div class="text-right">
<span class="font-headline font-bold text-on-surface">1h 55m</span>
<p class="text-[10px] text-tertiary uppercase font-black tracking-widest">Completed</p>
</div>
</div>
<!-- List Item 5 -->
<div class="flex items-center justify-between py-5 px-4 hover:bg-zinc-900/40 rounded-xl transition-all group">
<div class="flex items-center gap-6">
<div class="w-10 h-10 rounded-lg bg-zinc-900 flex items-center justify-center text-zinc-500 group-hover:text-primary transition-colors">
<span class="material-symbols-outlined" data-icon="fingerprint">fingerprint</span>
</div>
<div>
<h4 class="text-on-surface font-bold text-sm">Saturday, Oct 19</h4>
<p class="text-[10px] text-zinc-600 uppercase font-black tracking-widest">08:15 AM • Biometric</p>
</div>
</div>
<div class="text-right">
<span class="font-headline font-bold text-on-surface">1h 30m</span>
<p class="text-[10px] text-tertiary uppercase font-black tracking-widest">Completed</p>
</div>
</div>
</div>
</div>
</div>
</div>
</main>
<!-- Footer -->
<footer class="bg-zinc-950 w-full mt-auto px-8 py-12 border-t border-zinc-900 flex flex-col md:flex-row justify-between items-center gap-6">
<div class="flex flex-col md:items-start items-center">
<span class="font-headline font-black text-orange-500 tracking-tighter uppercase mb-4">THE OBSIDIAN ARENA</span>
<p class="font-inter text-[10px] uppercase tracking-[0.2em] font-medium text-zinc-600">© 2024 OBSIDIAN ARENA. ENGINEERED FOR PERFORMANCE.</p>
</div>
<div class="grid grid-cols-2 md:grid-cols-4 gap-8 md:gap-12">
<div>
<h5 class="text-zinc-400 font-bold text-[9px] uppercase tracking-widest mb-4">Legal</h5>
<ul class="space-y-2">
<li><a class="font-inter text-[10px] uppercase tracking-[0.2em] font-medium text-zinc-600 hover:text-white transition-colors" href="#">Privacy Policy</a></li>
<li><a class="font-inter text-[10px] uppercase tracking-[0.2em] font-medium text-zinc-600 hover:text-white transition-colors" href="#">Terms of Service</a></li>
</ul>
</div>
<div>
<h5 class="text-zinc-400 font-bold text-[9px] uppercase tracking-widest mb-4">Company</h5>
<ul class="space-y-2">
<li><a class="font-inter text-[10px] uppercase tracking-[0.2em] font-medium text-zinc-600 hover:text-white transition-colors" href="#">About Us</a></li>
<li><a class="font-inter text-[10px] uppercase tracking-[0.2em] font-medium text-zinc-600 hover:text-white transition-colors" href="#">Gym Rules</a></li>
</ul>
</div>
<div>
<h5 class="text-zinc-400 font-bold text-[9px] uppercase tracking-widest mb-4">Connect</h5>
<ul class="space-y-2">
<li><a class="font-inter text-[10px] uppercase tracking-[0.2em] font-medium text-zinc-600 hover:text-white transition-colors" href="#">Instagram</a></li>
<li><a class="font-inter text-[10px] uppercase tracking-[0.2em] font-medium text-zinc-600 hover:text-white transition-colors" href="#">Twitter</a></li>
</ul>
</div>
<div>
<h5 class="text-zinc-400 font-bold text-[9px] uppercase tracking-widest mb-4">Help</h5>
<ul class="space-y-2">
<li><a class="font-inter text-[10px] uppercase tracking-[0.2em] font-medium text-zinc-600 hover:text-white transition-colors" href="#">Support</a></li>
<li><a class="font-inter text-[10px] uppercase tracking-[0.2em] font-medium text-zinc-600 hover:text-white transition-colors" href="#">FAQ</a></li>
</ul>
</div>
</div>
</footer>
</body></html>


8. Brand: Break & Build — a premium modern gym.
Style: Dark mode, cinematic, luxury fitness brand aesthetic.
Fonts: Outfit (headings, bold), Inter (body text).
Color palette: Background #0A0A0F (deep dark), Cards #111118, Cards Hover #1A1A24, Elevated #16161F, Surface #1E1E2A, Text Primary #F5F5F7, Text Secondary #A1A1AA, Text Muted #71717A, Primary Orange #FF6B2C, Secondary Purple #7C3AED, Accent Green #06D6A0, Danger Red #FF4757.
Gradient: Orange-to-purple linear gradient used on hero text, CTA buttons, and featured badges.
Shadows: Deep black drop shadows on cards, orange glow on hover for primary elements.
Border radius: 12px for cards, 24px for pricing cards, full pill for buttons.
Style notes: Glassmorphism navbar with blur backdrop, smooth hover transitions (cards lift 4px), staggered fade-in animations on scroll. The website is a multi-page scrollable site with fixed top navigation.

Design a premium dark-mode gym MEMBER CHECK-IN HISTORY page for "Break & Build" gym. Logged-in member portal with sidebar, multi-section scrollable website page, NOT a poster.

TOP NAVIGATION BAR (same glassmorphism navbar):
Brand + "Break & Build" | nav links | "My Portal" pill.

SIDEBAR + MAIN CONTENT LAYOUT:

LEFT SIDEBAR (260px, dark card bg):
Avatar circle (80px, gradient) + "Arjun Mehta" + "Pro Plan — Monthly"
Nav: Dashboard, ✅ Check-in History (active, orange), Payments

RIGHT — MAIN CONTENT:

Heading: "Check-in History" with "History" in gradient text.
Subtitle: "Track your gym visits and stay consistent."

FILTER BAR (horizontal row):
Date picker: "From: Mar 1" — "To: Mar 28"
Method dropdown: "All Methods" (▼ chevron)
"Export CSV" outline button (right-aligned)

STATS ROW (3 cards):
Card 1: "Total Visits" label, "24" large bold.
Card 2: "Average Duration" label, "1h 42m" large bold.
Card 3: "Most Active Day" label, "Saturday" large bold.
Each card: dark elevated bg, border, rounded 12px.

HISTORY TABLE (desktop view):
Header row (dark bg, muted uppercase text): DATE | TIME IN | TIME OUT | DURATION | METHOD
Row 1: "Mar 28, 2026" | "06:15 AM" | "08:00 AM" | "1h 45m" | green "Biometric" badge
Row 2: "Mar 27, 2026" | "07:00 AM" | "09:10 AM" | "2h 10m" | purple "RFID" badge
Row 3: "Mar 26, 2026" | "06:30 AM" | "08:00 AM" | "1h 30m" | green "Biometric" badge
Row 4: "Mar 25, 2026" | "05:45 AM" | "07:45 AM" | "2h 00m" | gray "Manual" badge
Row 5: "Mar 24, 2026" | "07:15 AM" | "09:10 AM" | "1h 55m" | blue "QR Code" badge
Row 6: "Mar 23, 2026" | "06:00 AM" | "08:15 AM" | "2h 15m" | green "Biometric" badge
Row 7: "Mar 22, 2026" | "08:30 AM" | "10:00 AM" | "1h 30m" | purple "RFID" badge
Even rows slightly lighter bg. Hover highlights row.

PAGINATION (bottom):
"Showing 1–7 of 24 records" (muted) | ◀ Previous | 1 (active, orange) | 2 | 3 | 4 | ▶ Next

BOTTOM — FOOTER (same 4-column layout).

Make this a fully scrollable multi-section website page.

<!DOCTYPE html>

<html class="dark" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>Check-in History | OBDSIDIAN ARENA</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Lexend:wght@700;800;900&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<script id="tailwind-config">
      tailwind.config = {
        darkMode: "class",
        theme: {
          extend: {
            colors: {
              "inverse-on-surface": "#303036",
              "primary": "#ffb59a",
              "on-tertiary-fixed-variant": "#00513b",
              "primary-container": "#ff6b2c",
              "tertiary": "#27e0a9",
              "surface-container-high": "#2a292f",
              "tertiary-container": "#00ae81",
              "on-background": "#e4e1e9",
              "on-error": "#690005",
              "on-surface": "#e4e1e9",
              "surface-tint": "#ffb59a",
              "background": "#131318",
              "primary-fixed": "#ffdbcf",
              "on-secondary-fixed-variant": "#5a00c6",
              "tertiary-fixed-dim": "#27e0a9",
              "on-primary-fixed": "#380d00",
              "surface-container-highest": "#35343a",
              "secondary-fixed": "#eaddff",
              "outline-variant": "#594139",
              "primary-fixed-dim": "#ffb59a",
              "on-primary-container": "#5c1c00",
              "secondary-fixed-dim": "#d2bbff",
              "on-tertiary-container": "#003928",
              "tertiary-fixed": "#54fdc4",
              "outline": "#a98a7f",
              "on-surface-variant": "#e2bfb3",
              "on-secondary-fixed": "#25005a",
              "error-container": "#93000a",
              "error": "#ffb4ab",
              "secondary-container": "#6001d1",
              "surface-container-lowest": "#0e0e13",
              "surface-container": "#1f1f25",
              "on-tertiary-fixed": "#002116",
              "surface-container-low": "#1b1b20",
              "surface": "#131318",
              "on-secondary": "#3f008e",
              "inverse-primary": "#a83900",
              "on-secondary-container": "#c9aeff",
              "on-primary": "#5b1b00",
              "on-error-container": "#ffdad6",
              "on-primary-fixed-variant": "#802900",
              "secondary": "#d2bbff",
              "surface-bright": "#39383e",
              "surface-variant": "#35343a",
              "on-tertiary": "#003827",
              "surface-dim": "#131318",
              "inverse-surface": "#e4e1e9"
            },
            fontFamily: {
              "headline": ["Lexend"],
              "body": ["Inter"],
              "label": ["Inter"]
            },
            borderRadius: {"DEFAULT": "0.125rem", "lg": "0.25rem", "xl": "0.5rem", "full": "0.75rem"},
          },
        },
      }
    </script>
<style>
        .material-symbols-outlined {
            font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
        }
        .text-gradient {
            background: linear-gradient(to right, #ff6b2c, #6001d1);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .bg-kinetic-gradient {
            background: linear-gradient(135deg, #ff6b2c 0%, #6001d1 100%);
        }
    </style>
<style>
    body {
      min-height: max(884px, 100dvh);
    }
  </style>
  </head>
<body class="bg-surface-container-lowest text-on-surface font-body selection:bg-primary-container selection:text-white">
<!-- TopAppBar -->
<header class="bg-[#35343a]/60 dark:bg-[#35343a]/60 backdrop-blur-xl fixed top-0 w-full z-50 shadow-[0_0_24px_rgba(255,107,44,0.04)]">
<div class="flex justify-between items-center px-6 h-20 max-w-[1600px] mx-auto">
<div class="flex items-center gap-4">
<span class="material-symbols-outlined text-[#ffb59a]">menu</span>
<span class="font-['Lexend'] font-black tracking-tighter uppercase text-2xl tracking-[-0.02em] bg-gradient-to-r from-[#ff6b2c] to-[#6001d1] bg-clip-text text-transparent">OBDSIDIAN ARENA</span>
</div>
<nav class="hidden md:flex items-center gap-8 font-label text-sm font-bold uppercase tracking-widest">
<a class="text-[#e4e1e9] hover:opacity-80 transition-opacity" href="#">Schedule</a>
<a class="text-[#e4e1e9] hover:opacity-80 transition-opacity" href="#">Programs</a>
<a class="text-[#ffb59a] hover:opacity-80 transition-opacity" href="#">Community</a>
<button class="bg-kinetic-gradient px-6 py-2.5 rounded-full text-white text-xs font-black tracking-[0.1em] hover:opacity-90 active:scale-95 transition-all">MY PORTAL</button>
</nav>
<div class="flex items-center gap-3">
<img alt="Member profile avatar" class="w-10 h-10 rounded-full border-2 border-primary-container p-0.5" data-alt="professional portrait of a fit man with short dark hair in athletic wear looking confident" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBslBabX5p07_BtGwsej0L1txaUHIYUntxsP4spW8-R3pByMw3TIroTV5MT1wVTF31dDODoOPrpr6bfCNIOd9938tlCmYdz1a7LMGyijQuj5B307AUx8JgphSLVyy_wU9h2gqrSvgCljpr0_MiRtLawFPPORIiXlYa4aswc3lhyiTWxBhBhOji0xDN3pcG-ZqIOf9XpCVrAuBw3unKwzErq7rmlF0vdyKSxsa5swBQbQBUPDAQfyh1acD7B2nYZZRp8BpO9u6eia8Q"/>
</div>
</div>
</header>
<div class="flex min-h-screen pt-20">
<!-- NavigationDrawer (Sidebar) -->
<aside class="hidden lg:flex flex-col py-8 h-[calc(100vh-5rem)] w-72 bg-[#0e0e13] dark:bg-[#0e0e13] border-r border-[#35343a]/15 fixed left-0">
<!-- Profile Header -->
<div class="px-6 mb-10">
<div class="flex items-center gap-4">
<div class="w-16 h-16 rounded-full bg-kinetic-gradient p-1">
<img alt="User profile" class="w-full h-full rounded-full object-cover border-2 border-[#0e0e13]" data-alt="close up of Arjun Mehta a professional athlete with determined expression" src="https://lh3.googleusercontent.com/aida-public/AB6AXuB7MZNV67IB9OcyRuSVNmmoIdbuNejbJnof8YxW3j7OjebGL6UPNySyjNaz9lTIY3iiZKpVSdWJx22V0LM9SXl710XHf4_dgy-OIC0nzxerbLE9j3Qg9kQIavZ6sSfhmh0ySnYVqxG5nPwqSqYmCbQ9NQplzPBuoT1wEu3dKZg-uz6mFkanZmJmVOfIzPRAV7rVawm7BI21RHVZ8PUN8kyA74Et0jrA3f5ET2IJRywCQYjIwx80WfL3bL4v53MoFyJ1hbWQUzjWdwU"/>
</div>
<div>
<h3 class="font-headline font-black text-on-surface uppercase tracking-tight text-lg leading-tight">Arjun Mehta</h3>
<p class="font-label text-[10px] tracking-[0.1em] text-primary uppercase font-bold">Pro Level Member</p>
</div>
</div>
<div class="mt-4 inline-flex items-center px-2.5 py-0.5 rounded-full bg-tertiary-container/20 border border-tertiary/30">
<span class="w-1.5 h-1.5 rounded-full bg-tertiary mr-2"></span>
<span class="text-[10px] font-bold text-tertiary uppercase tracking-wider">Active</span>
</div>
</div>
<nav class="flex-1 space-y-2">
<a class="flex items-center gap-4 text-[#e4e1e9] hover:bg-[#1b1b20] mx-4 my-1 py-3 px-4 rounded-xl transition-colors font-['Lexend'] font-bold text-sm tracking-widest uppercase group" href="#">
<span class="material-symbols-outlined text-xl group-hover:text-primary transition-colors">dashboard</span>
<span>Dashboard</span>
</a>
<a class="flex items-center gap-4 bg-gradient-to-r from-[#ff6b2c] to-[#6001d1] text-white rounded-xl mx-4 my-1 py-3 px-4 transition-transform active:scale-98 font-['Lexend'] font-bold text-sm tracking-widest uppercase" href="#">
<span class="material-symbols-outlined text-xl">history</span>
<span>Check-in History</span>
</a>
<a class="flex items-center gap-4 text-[#e4e1e9] hover:bg-[#1b1b20] mx-4 my-1 py-3 px-4 rounded-xl transition-colors font-['Lexend'] font-bold text-sm tracking-widest uppercase group" href="#">
<span class="material-symbols-outlined text-xl group-hover:text-primary transition-colors">payments</span>
<span>Payments</span>
</a>
</nav>
<div class="px-8 mt-auto">
<div class="p-4 bg-surface-container-low rounded-xl border border-outline-variant/15">
<p class="text-[10px] font-bold text-on-surface-variant uppercase tracking-widest mb-1">Current Plan</p>
<p class="text-xs font-headline font-black text-white uppercase">Pro Plan — Monthly</p>
</div>
</div>
</aside>
<!-- Main Content Area -->
<main class="flex-1 lg:ml-72 p-6 md:p-10 bg-surface-container-lowest">
<div class="max-w-6xl mx-auto">
<!-- Page Header -->
<header class="mb-12">
<h1 class="text-4xl md:text-6xl font-headline font-black uppercase tracking-tighter mb-2">
                        Check-in <span class="text-gradient italic">History</span>
</h1>
<p class="text-on-surface-variant font-medium tracking-wide">Track your gym visits and stay consistent.</p>
</header>
<!-- Stats Grid -->
<div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-12">
<div class="bg-surface-container-low p-8 rounded-xl border border-outline-variant/10 hover:border-primary/20 transition-all group">
<div class="flex justify-between items-start mb-4">
<span class="text-[10px] font-bold text-on-surface-variant uppercase tracking-[0.2em]">Total Visits</span>
<span class="material-symbols-outlined text-primary opacity-40 group-hover:opacity-100 transition-opacity">calendar_today</span>
</div>
<div class="text-5xl font-headline font-black text-white leading-none">24</div>
<div class="mt-4 flex items-center text-[10px] font-bold text-tertiary uppercase">
<span class="material-symbols-outlined text-xs mr-1">trending_up</span>
                            +12% from last month
                        </div>
</div>
<div class="bg-surface-container-low p-8 rounded-xl border border-outline-variant/10 hover:border-secondary/20 transition-all group">
<div class="flex justify-between items-start mb-4">
<span class="text-[10px] font-bold text-on-surface-variant uppercase tracking-[0.2em]">Average Duration</span>
<span class="material-symbols-outlined text-secondary opacity-40 group-hover:opacity-100 transition-opacity">timer</span>
</div>
<div class="text-5xl font-headline font-black text-white leading-none">1h 42m</div>
<div class="mt-4 flex items-center text-[10px] font-bold text-on-surface-variant uppercase tracking-widest opacity-60">
                            Optimal performance zone
                        </div>
</div>
<div class="bg-surface-container-low p-8 rounded-xl border border-outline-variant/10 hover:border-tertiary/20 transition-all group">
<div class="flex justify-between items-start mb-4">
<span class="text-[10px] font-bold text-on-surface-variant uppercase tracking-[0.2em]">Most Active Day</span>
<span class="material-symbols-outlined text-tertiary opacity-40 group-hover:opacity-100 transition-opacity">bolt</span>
</div>
<div class="text-4xl md:text-5xl font-headline font-black text-white uppercase leading-none">Saturday</div>
<div class="mt-4 flex items-center text-[10px] font-bold text-on-surface-variant uppercase tracking-widest opacity-60">
                            Peak energy peak weekend
                        </div>
</div>
</div>
<!-- Filter Bar -->
<div class="bg-surface-container p-6 rounded-xl border border-outline-variant/5 mb-8 flex flex-col lg:flex-row gap-6 items-center justify-between">
<div class="flex flex-wrap gap-6 items-center w-full lg:w-auto">
<div class="flex flex-col gap-1.5">
<label class="text-[10px] font-bold text-on-surface-variant uppercase tracking-widest ml-1">Date Range</label>
<div class="flex items-center gap-2 bg-surface-container-lowest border border-outline-variant/20 rounded-lg px-4 py-2.5">
<span class="material-symbols-outlined text-sm text-primary opacity-60">calendar_month</span>
<span class="text-sm font-medium">Mar 1 — Mar 28</span>
</div>
</div>
<div class="flex flex-col gap-1.5">
<label class="text-[10px] font-bold text-on-surface-variant uppercase tracking-widest ml-1">Method</label>
<div class="flex items-center gap-2 bg-surface-container-lowest border border-outline-variant/20 rounded-lg px-4 py-2.5 min-w-[160px] justify-between">
<div class="flex items-center gap-2">
<span class="material-symbols-outlined text-sm text-secondary opacity-60">filter_list</span>
<span class="text-sm font-medium">All Methods</span>
</div>
<span class="material-symbols-outlined text-xs">keyboard_arrow_down</span>
</div>
</div>
</div>
<button class="w-full lg:w-auto border border-primary/30 text-primary hover:bg-primary/5 px-8 py-3 rounded-xl font-bold text-xs uppercase tracking-[0.1em] transition-all flex items-center justify-center gap-2 group">
<span class="material-symbols-outlined text-sm group-hover:translate-y-0.5 transition-transform">download</span>
                        Export CSV
                    </button>
</div>
<!-- History List -->
<div class="space-y-4">
<!-- Table Header (Desktop Only) -->
<div class="hidden md:grid grid-cols-5 px-8 py-4 bg-surface-container-low rounded-t-xl text-[10px] font-black uppercase tracking-[0.2em] text-on-surface-variant opacity-70">
<span>Date</span>
<span>Time Interval</span>
<span>Duration</span>
<span>Check-in Method</span>
<span class="text-right">Action</span>
</div>
<!-- Rows -->
<div class="space-y-2">
<!-- Row 1 -->
<div class="grid grid-cols-1 md:grid-cols-5 items-center px-6 md:px-8 py-6 bg-surface-container-low/50 hover:bg-surface-container-low rounded-xl border border-outline-variant/5 transition-colors group">
<div class="flex items-center gap-3 mb-4 md:mb-0">
<span class="text-sm font-headline font-bold text-white uppercase">Mar 28, 2026</span>
</div>
<div class="flex flex-col md:flex-row md:items-center gap-1 md:gap-2 mb-4 md:mb-0">
<span class="text-xs font-bold text-on-surface">06:15 AM - 08:00 AM</span>
</div>
<div class="text-xs font-medium text-on-surface-variant mb-4 md:mb-0">
                                1h 45m
                            </div>
<div class="mb-4 md:mb-0">
<span class="inline-flex items-center px-3 py-1 rounded-full bg-tertiary-container/10 border border-tertiary/20 text-[10px] font-black uppercase text-tertiary tracking-widest">
                                    Biometric
                                </span>
</div>
<div class="text-right">
<button class="text-on-surface-variant hover:text-white transition-colors">
<span class="material-symbols-outlined">more_horiz</span>
</button>
</div>
</div>
<!-- Row 2 -->
<div class="grid grid-cols-1 md:grid-cols-5 items-center px-6 md:px-8 py-6 bg-surface-container-low/50 hover:bg-surface-container-low rounded-xl border border-outline-variant/5 transition-colors group">
<div><span class="text-sm font-headline font-bold text-white uppercase">Mar 27, 2026</span></div>
<div><span class="text-xs font-bold text-on-surface">07:00 AM - 09:10 AM</span></div>
<div class="text-xs font-medium text-on-surface-variant">2h 10m</div>
<div>
<span class="inline-flex items-center px-3 py-1 rounded-full bg-secondary-container/10 border border-secondary/20 text-[10px] font-black uppercase text-secondary tracking-widest">
                                    RFID
                                </span>
</div>
<div class="text-right"><button class="text-on-surface-variant hover:text-white transition-colors"><span class="material-symbols-outlined">more_horiz</span></button></div>
</div>
<!-- Row 3 -->
<div class="grid grid-cols-1 md:grid-cols-5 items-center px-6 md:px-8 py-6 bg-surface-container-low/50 hover:bg-surface-container-low rounded-xl border border-outline-variant/5 transition-colors group">
<div><span class="text-sm font-headline font-bold text-white uppercase">Mar 26, 2026</span></div>
<div><span class="text-xs font-bold text-on-surface">06:30 AM - 08:00 AM</span></div>
<div class="text-xs font-medium text-on-surface-variant">1h 30m</div>
<div>
<span class="inline-flex items-center px-3 py-1 rounded-full bg-tertiary-container/10 border border-tertiary/20 text-[10px] font-black uppercase text-tertiary tracking-widest">
                                    Biometric
                                </span>
</div>
<div class="text-right"><button class="text-on-surface-variant hover:text-white transition-colors"><span class="material-symbols-outlined">more_horiz</span></button></div>
</div>
<!-- Row 4 -->
<div class="grid grid-cols-1 md:grid-cols-5 items-center px-6 md:px-8 py-6 bg-surface-container-low/50 hover:bg-surface-container-low rounded-xl border border-outline-variant/5 transition-colors group">
<div><span class="text-sm font-headline font-bold text-white uppercase">Mar 25, 2026</span></div>
<div><span class="text-xs font-bold text-on-surface">05:45 AM - 07:45 AM</span></div>
<div class="text-xs font-medium text-on-surface-variant">2h 00m</div>
<div>
<span class="inline-flex items-center px-3 py-1 rounded-full bg-surface-container-highest border border-outline-variant/30 text-[10px] font-black uppercase text-on-surface-variant tracking-widest">
                                    Manual
                                </span>
</div>
<div class="text-right"><button class="text-on-surface-variant hover:text-white transition-colors"><span class="material-symbols-outlined">more_horiz</span></button></div>
</div>
<!-- Row 5 -->
<div class="grid grid-cols-1 md:grid-cols-5 items-center px-6 md:px-8 py-6 bg-surface-container-low/50 hover:bg-surface-container-low rounded-xl border border-outline-variant/5 transition-colors group">
<div><span class="text-sm font-headline font-bold text-white uppercase">Mar 24, 2026</span></div>
<div><span class="text-xs font-bold text-on-surface">07:15 AM - 09:10 AM</span></div>
<div class="text-xs font-medium text-on-surface-variant">1h 55m</div>
<div>
<span class="inline-flex items-center px-3 py-1 rounded-full bg-primary-container/10 border border-primary/20 text-[10px] font-black uppercase text-primary tracking-widest">
                                    QR Code
                                </span>
</div>
<div class="text-right"><button class="text-on-surface-variant hover:text-white transition-colors"><span class="material-symbols-outlined">more_horiz</span></button></div>
</div>
</div>
</div>
<!-- Pagination -->
<div class="mt-12 flex flex-col md:flex-row items-center justify-between gap-6 border-t border-outline-variant/10 pt-8">
<p class="text-[10px] font-bold text-on-surface-variant uppercase tracking-widest">Showing 1–7 of 24 records</p>
<div class="flex items-center gap-2">
<button class="p-2 rounded-lg bg-surface-container hover:bg-surface-container-high transition-colors text-on-surface-variant disabled:opacity-30" disabled="">
<span class="material-symbols-outlined text-sm">arrow_back_ios_new</span>
</button>
<button class="w-10 h-10 rounded-lg bg-kinetic-gradient text-white text-xs font-black shadow-lg shadow-primary/10">1</button>
<button class="w-10 h-10 rounded-lg bg-surface-container hover:bg-surface-container-high text-xs font-bold transition-colors">2</button>
<button class="w-10 h-10 rounded-lg bg-surface-container hover:bg-surface-container-high text-xs font-bold transition-colors">3</button>
<button class="w-10 h-10 rounded-lg bg-surface-container hover:bg-surface-container-high text-xs font-bold transition-colors">4</button>
<button class="p-2 rounded-lg bg-surface-container hover:bg-surface-container-high transition-colors">
<span class="material-symbols-outlined text-sm">arrow_forward_ios</span>
</button>
</div>
</div>
</div>
</main>
</div>
<!-- Footer -->
<footer class="w-full py-12 px-8 mt-20 bg-[#0e0e13] dark:bg-[#0e0e13] border-t border-[#35343a]/15">
<div class="max-w-7xl mx-auto flex flex-col md:flex-row justify-between items-center gap-8">
<div class="flex flex-col items-center md:items-start gap-2">
<span class="text-xl font-headline font-black uppercase tracking-tighter text-[#e4e1e9] opacity-50">OBSIDIAN ARENA</span>
<p class="font-['Inter'] text-[10px] tracking-[0.05em] uppercase font-medium text-[#ffb59a]">© 2024 OBSIDIAN ARENA PERFORMANCE. ALL RIGHTS RESERVED.</p>
</div>
<div class="flex flex-wrap justify-center gap-8">
<div class="flex flex-col gap-3">
<span class="text-[10px] font-bold text-on-surface tracking-widest uppercase">Support</span>
<a class="font-['Inter'] text-[10px] tracking-[0.05em] uppercase font-medium text-[#e4e1e9]/60 hover:text-white transition-colors" href="#">Help Center</a>
<a class="font-['Inter'] text-[10px] tracking-[0.05em] uppercase font-medium text-[#e4e1e9]/60 hover:text-white transition-colors" href="#">Contact Us</a>
</div>
<div class="flex flex-col gap-3">
<span class="text-[10px] font-bold text-on-surface tracking-widest uppercase">Legal</span>
<a class="font-['Inter'] text-[10px] tracking-[0.05em] uppercase font-medium text-[#e4e1e9]/60 hover:text-white transition-colors" href="#">Privacy Policy</a>
<a class="font-['Inter'] text-[10px] tracking-[0.05em] uppercase font-medium text-[#e4e1e9]/60 hover:text-white transition-colors" href="#">Terms of Service</a>
</div>
<div class="flex flex-col gap-3">
<span class="text-[10px] font-bold text-on-surface tracking-widest uppercase">Social</span>
<div class="flex gap-4">
<span class="material-symbols-outlined text-[#e4e1e9]/60 hover:text-primary transition-colors cursor-pointer">share</span>
<span class="material-symbols-outlined text-[#e4e1e9]/60 hover:text-primary transition-colors cursor-pointer">public</span>
</div>
</div>
</div>
</div>
</footer>
</body></html>


9. Brand: Break & Build — a premium modern gym.
Style: Dark mode, cinematic, luxury fitness brand aesthetic.
Fonts: Outfit (headings, bold), Inter (body text).
Color palette: Background #0A0A0F (deep dark), Cards #111118, Cards Hover #1A1A24, Elevated #16161F, Surface #1E1E2A, Text Primary #F5F5F7, Text Secondary #A1A1AA, Text Muted #71717A, Primary Orange #FF6B2C, Secondary Purple #7C3AED, Accent Green #06D6A0, Danger Red #FF4757.
Gradient: Orange-to-purple linear gradient used on hero text, CTA buttons, and featured badges.
Shadows: Deep black drop shadows on cards, orange glow on hover for primary elements.
Border radius: 12px for cards, 24px for pricing cards, full pill for buttons.
Style notes: Glassmorphism navbar with blur backdrop, smooth hover transitions (cards lift 4px), staggered fade-in animations on scroll. The website is a multi-page scrollable site with fixed top navigation.

Design a premium dark-mode gym MEMBER PAYMENTS page for "Break & Build" gym. Logged-in member portal with sidebar, multi-section scrollable website page, NOT a poster.

TOP NAVIGATION BAR (same glassmorphism navbar):
Brand + "Break & Build" | nav links | "My Portal" pill.

SIDEBAR + MAIN CONTENT LAYOUT:

LEFT SIDEBAR (260px, dark card bg):
Avatar (80px gradient) + "Arjun Mehta" + "Pro Plan — Monthly"
Nav: Dashboard, ✅ Check-in History, 💳 Payments (active, orange)

RIGHT — MAIN CONTENT:

Heading: "Payments" with gradient styling.
Subtitle: "View your payment history and manage renewals."

OUTSTANDING BALANCE BANNER (full-width, orange-tinted background with orange left border, rounded 12px):
"Your membership expires in 23 days" in white bold.
"₹2,499" in very large bold white Outfit.
Two buttons: "Pay Now →" (gradient pill) and "Generate UPI Link" (outline pill).

PAYMENT SUMMARY ROW (3 cards):
Card 1: "Total Paid" label, "₹24,990" large bold, "Lifetime" muted.
Card 2: "Current Plan" label, "₹2,499" large bold, "Pro Monthly" muted.
Card 3: "Next Renewal" label, "Apr 20" large bold, "Auto-reminder via WhatsApp" muted.

PAYMENT HISTORY TABLE:
Header row (dark, muted uppercase): DATE | DESCRIPTION | AMOUNT | STATUS | PAYMENT LINK
Row 1: "Mar 20, 2026" | "Pro Plan — Monthly Renewal" | "₹2,499" | green "Paid" pill | "Copy UPI" link
Row 2: "Feb 20, 2026" | "Pro Plan — Monthly Renewal" | "₹2,499" | green "Paid" pill | "Copy UPI" link
Row 3: "Jan 20, 2026" | "Pro Plan — Monthly Renewal" | "₹2,499" | green "Paid" pill | "Copy UPI" link
Row 4: "Dec 20, 2025" | "Pro Plan — Monthly Renewal" | "₹2,499" | green "Paid" pill | "Copy UPI" link
Row 5: "Dec 05, 2025" | "HIIT Blast — Drop-in" | "₹500" | green "Paid" pill | "Copy UPI" link
Row 6: "Nov 20, 2025" | "Basic Plan — Monthly" | "₹999" | green "Paid" pill | "Copy UPI" link
Even rows slightly lighter. Hover highlights.

PAGINATION:
"Showing 1–6 of 18 payments" | ◀ Previous | 1 | 2 | 3 | ▶ Next

BOTTOM — FOOTER (same 4-column layout).

Make this a fully scrollable multi-section website page.

<!DOCTYPE html>

<html class="dark" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>Member Payments | MY PORTAL</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@100..900&amp;family=Inter:wght@100..900&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<script id="tailwind-config">
      tailwind.config = {
        darkMode: "class",
        theme: {
          extend: {
            colors: {
              "tertiary-container": "#00ae81",
              "on-secondary-container": "#c9aeff",
              "on-error": "#690005",
              "outline-variant": "#594139",
              "on-error-container": "#ffdad6",
              "background": "#0A0A0F",
              "secondary-fixed-dim": "#d2bbff",
              "primary-fixed-dim": "#ffb59a",
              "primary-fixed": "#ffdbcf",
              "on-surface-variant": "#e2bfb3",
              "on-tertiary-fixed": "#002116",
              "outline": "#a98a7f",
              "secondary": "#d2bbff",
              "tertiary": "#27e0a9",
              "surface-container-low": "#1b1b20",
              "tertiary-fixed": "#54fdc4",
              "surface-variant": "#35343a",
              "secondary-fixed": "#eaddff",
              "primary": "#ffb59a",
              "on-secondary-fixed": "#25005a",
              "error": "#ffb4ab",
              "on-primary-fixed-variant": "#802900",
              "on-secondary-fixed-variant": "#5a00c6",
              "surface-container-highest": "#35343a",
              "on-surface": "#e4e1e9",
              "inverse-primary": "#a83900",
              "surface-dim": "#131318",
              "inverse-on-surface": "#303036",
              "on-primary": "#5b1b00",
              "surface-container-lowest": "#0e0e13",
              "primary-container": "#ff6b2c",
              "on-primary-fixed": "#380d00",
              "error-container": "#93000a",
              "surface-container-high": "#2a292f",
              "on-tertiary": "#003827",
              "surface": "#131318",
              "surface-bright": "#39383e",
              "on-tertiary-fixed-variant": "#00513b",
              "surface-tint": "#ffb59a",
              "tertiary-fixed-dim": "#27e0a9",
              "surface-container": "#1f1f25",
              "on-primary-container": "#5c1c00",
              "on-secondary": "#3f008e",
              "secondary-container": "#6001d1",
              "on-tertiary-container": "#003928",
              "on-background": "#e4e1e9",
              "inverse-surface": "#e4e1e9"
            },
            fontFamily: {
              "headline": ["Lexend"],
              "body": ["Inter"],
              "label": ["Inter"]
            },
            borderRadius: {"DEFAULT": "0.125rem", "lg": "0.25rem", "xl": "0.75rem", "full": "0.75rem"},
          },
        },
      }
    </script>
<style>
        .material-symbols-outlined {
            font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
        }
        .bg-obsidian-void { background-color: #0A0A0F; }
        .bg-obsidian-card { background-color: #111118; }
        .gradient-text {
            background: linear-gradient(to right, #ff6b2c, #7C3AED);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .gradient-btn {
            background: linear-gradient(to right, #ff6b2c, #6001d1);
        }
    </style>
<style>
    body {
      min-height: max(884px, 100dvh);
    }
  </style>
  </head>
<body class="bg-background text-on-surface font-body selection:bg-primary/30">
<!-- NavigationDrawer Shell (Desktop Sidebar) -->
<aside class="hidden md:flex flex-col h-screen py-8 bg-[#0e0e13] fixed left-0 top-0 z-40 w-72 border-r border-surface-variant/10">
<div class="px-8 mb-10">
<h1 class="text-2xl font-black text-[#ffb59a] font-headline tracking-widest">OBSIDIAN</h1>
</div>
<!-- Member Profile Header -->
<div class="px-6 mb-12">
<div class="flex flex-col items-start gap-4">
<div class="w-20 h-20 rounded-full p-1 bg-gradient-to-tr from-[#ff6b2c] to-[#6001d1]">
<img alt="Arjun Mehta" class="w-full h-full rounded-full object-cover border-2 border-[#0e0e13]" data-alt="close-up portrait of a determined South Asian male athlete in a gym setting with soft dramatic lighting" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBY2ubs1eXQWJd3Iwjf9BygwGhukgbtYCmeys_OR2k7NhDhnwg5q6KhyCZCkAIsKPg15tortQBCupRvMZK6GNTdH5ClPPVAZKQ311bwbTxsY2oiUHtoZQTHzPVc8zUqmLsZWoOZy0XOKpBP20bc7T6YlAXQCKX2dZSqWT7xXrqGf5sVCeAHyCuBs_lxhxqRw7OwwOreootalerF0HzEAtnggm3JU6UhI8h2M-zpBniEGupdHtH2iqp_7SXdJyAmtGmuDPAMQ3RxPlA"/>
</div>
<div>
<h2 class="font-headline font-bold text-lg text-on-surface leading-tight">Arjun Mehta</h2>
<p class="text-primary text-xs font-bold tracking-widest uppercase mt-1">Pro Plan — Monthly</p>
<p class="text-on-surface/40 text-[10px] mt-1 font-mono tracking-tighter">ID: 8829</p>
</div>
</div>
</div>
<!-- Navigation Items -->
<nav class="flex-1 space-y-2 px-4">
<a class="flex items-center gap-4 text-[#e4e1e9] hover:bg-[#1b1b20] rounded-xl px-4 py-3 transition-colors font-headline font-bold text-sm tracking-wide" href="#">
<span class="material-symbols-outlined" data-icon="dashboard">dashboard</span>
                Dashboard
            </a>
<a class="flex items-center gap-4 text-[#e4e1e9] hover:bg-[#1b1b20] rounded-xl px-4 py-3 transition-colors font-headline font-bold text-sm tracking-wide" href="#">
<span class="material-symbols-outlined" data-icon="history">history</span>
                Check-in History
            </a>
<a class="flex items-center gap-4 bg-gradient-to-r from-[#ff6b2c] to-[#6001d1] text-white rounded-xl px-4 py-3 font-headline font-bold text-sm tracking-wide shadow-lg shadow-primary-container/20" href="#">
<span class="material-symbols-outlined" data-icon="payments">payments</span>
                Payments
            </a>
</nav>
<div class="mt-auto px-8">
<button class="flex items-center gap-3 text-on-surface/40 hover:text-error transition-colors text-sm font-bold">
<span class="material-symbols-outlined text-sm" data-icon="logout">logout</span>
                Sign Out
            </button>
</div>
</aside>
<!-- Main Content Area -->
<main class="md:ml-72 min-h-screen pb-20">
<!-- TopAppBar (Mobile & Contextual Header) -->
<header class="bg-surface_container_high/60 backdrop-blur-xl docked full-width top-0 sticky z-50 flex justify-between items-center w-full px-6 h-16 md:px-12">
<div class="flex items-center gap-4 md:hidden">
<span class="material-symbols-outlined text-[#ffb59a]" data-icon="menu">menu</span>
<span class="font-headline font-black tracking-tighter uppercase text-[#ffb59a]">MY PORTAL</span>
</div>
<div class="hidden md:block">
<span class="text-on-surface/40 text-xs font-bold tracking-widest uppercase">Member Services / Billing</span>
</div>
<div class="flex items-center gap-4">
<span class="material-symbols-outlined text-on-surface/60 cursor-pointer hover:text-primary transition-colors" data-icon="notifications">notifications</span>
<div class="w-8 h-8 rounded-full bg-surface-container-highest flex items-center justify-center border border-outline-variant/20">
<span class="material-symbols-outlined text-xs" data-icon="person">person</span>
</div>
</div>
</header>
<!-- Content Canvas -->
<div class="px-6 md:px-12 py-10 max-w-7xl mx-auto">
<!-- Page Heading -->
<div class="mb-12">
<h1 class="text-4xl md:text-6xl font-headline font-black tracking-tighter mb-2 gradient-text">Payments</h1>
<p class="text-on-surface/60 font-medium tracking-tight">View your payment history and manage renewals.</p>
</div>
<!-- Outstanding Balance Banner -->
<section class="mb-12 bg-primary/10 border-l-4 border-primary-container rounded-xl p-8 flex flex-col md:flex-row md:items-center justify-between gap-8 relative overflow-hidden group">
<div class="absolute -right-10 -top-10 w-48 h-48 bg-primary/5 rounded-full blur-3xl group-hover:bg-primary/10 transition-colors"></div>
<div>
<span class="text-primary font-headline font-extrabold uppercase tracking-widest text-xs mb-2 block">Outstanding Balance</span>
<h2 class="text-on-surface/80 font-medium mb-1">Your membership expires in <span class="text-on-surface font-bold">23 days</span></h2>
<div class="text-5xl font-black font-headline text-on-surface tracking-tight">₹2,499</div>
</div>
<div class="flex flex-wrap items-center gap-4 z-10">
<button class="gradient-btn text-white px-8 py-4 rounded-full font-headline font-black text-sm uppercase tracking-widest hover:scale-105 transition-transform active:scale-95 flex items-center gap-2">
                        Pay Now <span class="material-symbols-outlined text-sm" data-icon="arrow_forward">arrow_forward</span>
</button>
<button class="bg-transparent border border-primary/30 text-primary px-8 py-4 rounded-full font-headline font-black text-sm uppercase tracking-widest hover:bg-primary/5 transition-colors">
                        Generate UPI Link
                    </button>
</div>
</section>
<!-- Payment Summary Row -->
<div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-12">
<div class="bg-surface-container-low p-8 rounded-xl border border-white/5 hover:border-primary/20 transition-colors">
<p class="text-on-surface/40 text-xs font-bold uppercase tracking-[0.1em] mb-4">Total Paid</p>
<div class="flex items-end justify-between">
<span class="text-3xl font-black font-headline text-on-surface">₹24,990</span>
<span class="material-symbols-outlined text-primary/40 text-4xl" data-icon="account_balance_wallet">account_balance_wallet</span>
</div>
</div>
<div class="bg-surface-container-low p-8 rounded-xl border border-white/5 hover:border-secondary/20 transition-colors">
<p class="text-on-surface/40 text-xs font-bold uppercase tracking-[0.1em] mb-4">Current Plan</p>
<div class="flex items-end justify-between">
<span class="text-3xl font-black font-headline text-on-surface">₹2,499</span>
<span class="material-symbols-outlined text-secondary/40 text-4xl" data-icon="fitness_center">fitness_center</span>
</div>
</div>
<div class="bg-surface-container-low p-8 rounded-xl border border-white/5 hover:border-tertiary/20 transition-colors">
<p class="text-on-surface/40 text-xs font-bold uppercase tracking-[0.1em] mb-4">Next Renewal</p>
<div class="flex items-end justify-between">
<span class="text-3xl font-black font-headline text-on-surface">Apr 20</span>
<span class="material-symbols-outlined text-tertiary/40 text-4xl" data-icon="event_repeat">event_repeat</span>
</div>
</div>
</div>
<!-- Payment History Table -->
<section class="bg-surface-container-low rounded-xl overflow-hidden border border-white/5">
<div class="px-8 py-6 border-b border-white/5 flex justify-between items-center">
<h3 class="font-headline font-bold text-lg">Transaction History</h3>
<button class="text-primary text-xs font-bold uppercase tracking-widest hover:underline flex items-center gap-1">
                        Download All <span class="material-symbols-outlined text-sm" data-icon="download">download</span>
</button>
</div>
<div class="overflow-x-auto">
<table class="w-full text-left">
<thead>
<tr class="bg-surface-container-high/30">
<th class="px-8 py-4 text-[10px] font-black uppercase tracking-[0.2em] text-on-surface/40">Date</th>
<th class="px-8 py-4 text-[10px] font-black uppercase tracking-[0.2em] text-on-surface/40">Description</th>
<th class="px-8 py-4 text-[10px] font-black uppercase tracking-[0.2em] text-on-surface/40">Amount</th>
<th class="px-8 py-4 text-[10px] font-black uppercase tracking-[0.2em] text-on-surface/40">Status</th>
<th class="px-8 py-4 text-[10px] font-black uppercase tracking-[0.2em] text-on-surface/40">Payment Link</th>
</tr>
</thead>
<tbody class="divide-y divide-white/5">
<tr class="hover:bg-white/5 transition-colors group">
<td class="px-8 py-6 text-sm font-medium text-on-surface/80">Mar 20, 2026</td>
<td class="px-8 py-6 text-sm font-bold text-on-surface">Monthly Membership — Pro</td>
<td class="px-8 py-6 text-sm font-black text-on-surface">₹2,499</td>
<td class="px-8 py-6">
<span class="px-3 py-1 rounded-full bg-tertiary/10 text-tertiary text-[10px] font-black uppercase tracking-widest border border-tertiary/20">Paid</span>
</td>
<td class="px-8 py-6">
<button class="text-on-surface/40 group-hover:text-primary transition-colors">
<span class="material-symbols-outlined text-lg" data-icon="receipt_long">receipt_long</span>
</button>
</td>
</tr>
<tr class="hover:bg-white/5 transition-colors group">
<td class="px-8 py-6 text-sm font-medium text-on-surface/80">Feb 20, 2026</td>
<td class="px-8 py-6 text-sm font-bold text-on-surface">Monthly Membership — Pro</td>
<td class="px-8 py-6 text-sm font-black text-on-surface">₹2,499</td>
<td class="px-8 py-6">
<span class="px-3 py-1 rounded-full bg-tertiary/10 text-tertiary text-[10px] font-black uppercase tracking-widest border border-tertiary/20">Paid</span>
</td>
<td class="px-8 py-6">
<button class="text-on-surface/40 group-hover:text-primary transition-colors">
<span class="material-symbols-outlined text-lg" data-icon="receipt_long">receipt_long</span>
</button>
</td>
</tr>
<tr class="hover:bg-white/5 transition-colors group">
<td class="px-8 py-6 text-sm font-medium text-on-surface/80">Jan 20, 2026</td>
<td class="px-8 py-6 text-sm font-bold text-on-surface">Monthly Membership — Pro</td>
<td class="px-8 py-6 text-sm font-black text-on-surface">₹2,499</td>
<td class="px-8 py-6">
<span class="px-3 py-1 rounded-full bg-tertiary/10 text-tertiary text-[10px] font-black uppercase tracking-widest border border-tertiary/20">Paid</span>
</td>
<td class="px-8 py-6">
<button class="text-on-surface/40 group-hover:text-primary transition-colors">
<span class="material-symbols-outlined text-lg" data-icon="receipt_long">receipt_long</span>
</button>
</td>
</tr>
<tr class="hover:bg-white/5 transition-colors group">
<td class="px-8 py-6 text-sm font-medium text-on-surface/80">Dec 20, 2025</td>
<td class="px-8 py-6 text-sm font-bold text-on-surface">Annual PT Pack — 12 Sessions</td>
<td class="px-8 py-6 text-sm font-black text-on-surface">₹12,500</td>
<td class="px-8 py-6">
<span class="px-3 py-1 rounded-full bg-tertiary/10 text-tertiary text-[10px] font-black uppercase tracking-widest border border-tertiary/20">Paid</span>
</td>
<td class="px-8 py-6">
<button class="text-on-surface/40 group-hover:text-primary transition-colors">
<span class="material-symbols-outlined text-lg" data-icon="receipt_long">receipt_long</span>
</button>
</td>
</tr>
<tr class="hover:bg-white/5 transition-colors group">
<td class="px-8 py-6 text-sm font-medium text-on-surface/80">Dec 20, 2025</td>
<td class="px-8 py-6 text-sm font-bold text-on-surface">Monthly Membership — Pro</td>
<td class="px-8 py-6 text-sm font-black text-on-surface">₹2,499</td>
<td class="px-8 py-6">
<span class="px-3 py-1 rounded-full bg-tertiary/10 text-tertiary text-[10px] font-black uppercase tracking-widest border border-tertiary/20">Paid</span>
</td>
<td class="px-8 py-6">
<button class="text-on-surface/40 group-hover:text-primary transition-colors">
<span class="material-symbols-outlined text-lg" data-icon="receipt_long">receipt_long</span>
</button>
</td>
</tr>
<tr class="hover:bg-white/5 transition-colors group">
<td class="px-8 py-6 text-sm font-medium text-on-surface/80">Nov 20, 2025</td>
<td class="px-8 py-6 text-sm font-bold text-on-surface">Monthly Membership — Pro</td>
<td class="px-8 py-6 text-sm font-black text-on-surface">₹2,499</td>
<td class="px-8 py-6">
<span class="px-3 py-1 rounded-full bg-tertiary/10 text-tertiary text-[10px] font-black uppercase tracking-widest border border-tertiary/20">Paid</span>
</td>
<td class="px-8 py-6">
<button class="text-on-surface/40 group-hover:text-primary transition-colors">
<span class="material-symbols-outlined text-lg" data-icon="receipt_long">receipt_long</span>
</button>
</td>
</tr>
</tbody>
</table>
</div>
<!-- Pagination -->
<div class="px-8 py-6 border-t border-white/5 flex flex-col md:flex-row justify-between items-center gap-6">
<p class="text-on-surface/40 text-xs font-bold uppercase tracking-widest">Showing 1–6 of 18 payments</p>
<div class="flex items-center gap-2">
<button class="w-10 h-10 flex items-center justify-center rounded-lg border border-white/10 hover:bg-white/5 disabled:opacity-30 disabled:hover:bg-transparent" disabled="">
<span class="material-symbols-outlined text-sm" data-icon="chevron_left">chevron_left</span>
</button>
<button class="w-10 h-10 flex items-center justify-center rounded-lg bg-primary-container text-on-primary-fixed font-black text-xs">1</button>
<button class="w-10 h-10 flex items-center justify-center rounded-lg border border-white/10 hover:bg-white/5 text-on-surface/60 font-black text-xs">2</button>
<button class="w-10 h-10 flex items-center justify-center rounded-lg border border-white/10 hover:bg-white/5 text-on-surface/60 font-black text-xs">3</button>
<button class="w-10 h-10 flex items-center justify-center rounded-lg border border-white/10 hover:bg-white/5">
<span class="material-symbols-outlined text-sm" data-icon="chevron_right">chevron_right</span>
</button>
</div>
</div>
</section>
</div>
<!-- Footer Shell -->
<footer class="w-full mt-20 border-t border-[#35343a]/15 bg-[#0e0e13] grid grid-cols-1 md:grid-cols-4 gap-8 px-12 py-16">
<div class="col-span-1 md:col-span-2">
<span class="text-lg font-black text-[#e4e1e9] font-headline tracking-widest">OBSIDIAN ARENA</span>
<p class="text-[#e4e1e9]/60 text-xs mt-4 leading-relaxed max-w-sm uppercase tracking-wider">
                    Engineered for those who thrive in the dark. Break your limits, build your legacy.
                </p>
<p class="mt-8 text-[10px] font-headline text-on-surface/40 uppercase tracking-[0.2em]">© 2024 OBSIDIAN ARENA. ALL LIMITS DEFIED.</p>
</div>
<div>
<h4 class="text-[#ffb59a] text-xs font-black uppercase tracking-widest mb-6">Support</h4>
<ul class="space-y-4">
<li><a class="text-[#e4e1e9]/60 text-xs uppercase tracking-widest hover:text-[#ffb59a] transition-colors" href="#">Contact Support</a></li>
<li><a class="text-[#e4e1e9]/60 text-xs uppercase tracking-widest hover:text-[#ffb59a] transition-colors" href="#">Membership Rules</a></li>
</ul>
</div>
<div>
<h4 class="text-[#ffb59a] text-xs font-black uppercase tracking-widest mb-6">Legal</h4>
<ul class="space-y-4">
<li><a class="text-[#e4e1e9]/60 text-xs uppercase tracking-widest hover:text-[#ffb59a] transition-colors" href="#">Privacy Policy</a></li>
<li><a class="text-[#e4e1e9]/60 text-xs uppercase tracking-widest hover:text-[#ffb59a] transition-colors" href="#">Terms of Service</a></li>
</ul>
</div>
</footer>
</main>
<!-- Mobile Bottom Nav (Suppressed for transactional context if focused, but here for demo) -->
<div class="md:hidden fixed bottom-0 left-0 right-0 bg-surface_container_high/90 backdrop-blur-xl h-16 flex justify-around items-center border-t border-white/5 z-50">
<a class="flex flex-col items-center gap-1 text-on-surface/40" href="#">
<span class="material-symbols-outlined" data-icon="dashboard">dashboard</span>
<span class="text-[8px] font-black uppercase">Home</span>
</a>
<a class="flex flex-col items-center gap-1 text-[#ffb59a]" href="#">
<span class="material-symbols-outlined" data-icon="payments" style="font-variation-settings: 'FILL' 1;">payments</span>
<span class="text-[8px] font-black uppercase">Pay</span>
</a>
<a class="flex flex-col items-center gap-1 text-on-surface/40" href="#">
<span class="material-symbols-outlined" data-icon="history">history</span>
<span class="text-[8px] font-black uppercase">History</span>
</a>
</div>
</body></html>


10. Brand: Break & Build — a premium modern gym.
Style: Dark mode, cinematic, luxury fitness brand aesthetic.
Fonts: Outfit (headings, bold), Inter (body text).
Color palette: Background #0A0A0F (deep dark), Cards #111118, Cards Hover #1A1A24, Elevated #16161F, Surface #1E1E2A, Text Primary #F5F5F7, Text Secondary #A1A1AA, Text Muted #71717A, Primary Orange #FF6B2C, Secondary Purple #7C3AED, Accent Green #06D6A0, Danger Red #FF4757.
Gradient: Orange-to-purple linear gradient used on hero text, CTA buttons, and featured badges.
Shadows: Deep black drop shadows on cards, orange glow on hover for primary elements.
Border radius: 12px for cards, 24px for pricing cards, full pill for buttons.
Style notes: Glassmorphism navbar with blur backdrop, smooth hover transitions (cards lift 4px), staggered fade-in animations on scroll. The website is a multi-page scrollable site with fixed top navigation.

Design a premium dark-mode FRONT DESK CHECK-IN screen for a gym called "Break & Build". This is a staff-facing full-page web app screen for checking members in and out. It must be optimized for large screens and touch. NOT a poster — it's a functional full-page web application.

TOP BAR (dark, 64px height):
Left: "🏋️ Break & Build — Front Desk" in bold white Outfit.
Center: Current date "Saturday, March 28, 2026" in muted text, and large live clock "6:15 AM" in white.
Right: Branch dropdown "Main Branch ▼" and ⚙️ Settings icon.

SEARCH AREA (center of page, large and prominent):
Large dark search input field (rounded 16px, padding 24px, 24px font, placeholder "Search member by name, phone, email, or ID...") with a search icon on the left.
This search field should dominate the screen — it's the primary action.

QUICK STATS STRIP (horizontal row below search, 4 cards):
Card 1: "Today's Check-ins" label, "47" large bold green.
Card 2: "Currently Inside" label, "12" large bold white.
Card 3: "Peak Hour" label, "6:00 AM - 8:00 AM" white.
Card 4: "Capacity" label, "60%" large bold, with a horizontal progress bar filled to 60% in green.
Each card: dark elevated bg, rounded 12px, padding 20px.

ACTIVE CHECK-IN CARD (center, appears when member is selected):
Dark card with orange left border, rounded 16px, padding 32px, max-width 600px centered.
Left: Member photo circle (120px, gradient bg with 👤).
Right: "Arjun Mehta" in large bold white Outfit (28px).
"Pro Plan — Active" in green text.
"Last check-in: Today 6:15 AM" in muted text.
Status: Green dot + "NOT CHECKED IN" in green uppercase text.
Large action button: "✓ CHECK IN" — green gradient pill button (48px tall, 24px font, white text, green glow shadow).
After check-in: button changes to orange "CHECK OUT" and success animation shows green checkmark with member name.

RECENT ACTIVITY FEED (bottom of page):
Heading: "Recent Activity" in bold white.
Horizontal scrollable list of last 10 check-ins:
Each: small avatar circle, "Arjun Mehta", "6:15 AM", green "Biometric" badge.
More items: "Priya Sharma — 6:10 AM — RFID" / "Amit Singh — 6:05 AM — Manual" / "Neha Gupta — 5:55 AM — QR Code" / etc.
Dark card bg for each item, rounded 12px.

Make this a functional full-page web application screen, optimized for desk use.

<!DOCTYPE html>

<html class="dark" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>OBSIDIAN ARENA | Front Desk</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Lexend:wght@700;800;900&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<script id="tailwind-config">
      tailwind.config = {
        darkMode: "class",
        theme: {
          extend: {
            colors: {
              "primary-fixed-dim": "#ffb59a",
              "on-secondary": "#3f008e",
              "on-error-container": "#ffdad6",
              "primary": "#ffb59a",
              "inverse-surface": "#e4e1e9",
              "surface-container": "#1f1f25",
              "secondary-fixed": "#eaddff",
              "on-tertiary-fixed-variant": "#00513b",
              "surface-dim": "#131318",
              "primary-container": "#ff6b2c",
              "surface-tint": "#ffb59a",
              "on-secondary-fixed-variant": "#5a00c6",
              "on-secondary-container": "#c9aeff",
              "primary-fixed": "#ffdbcf",
              "tertiary-fixed-dim": "#27e0a9",
              "on-tertiary-fixed": "#002116",
              "secondary-container": "#6001d1",
              "surface-container-low": "#1b1b20",
              "surface-container-highest": "#35343a",
              "error": "#ffb4ab",
              "on-primary-fixed-variant": "#802900",
              "outline": "#a98a7f",
              "tertiary-container": "#00ae81",
              "background": "#131318",
              "on-surface": "#e4e1e9",
              "on-error": "#690005",
              "tertiary-fixed": "#54fdc4",
              "surface-bright": "#39383e",
              "surface-container-high": "#2a292f",
              "surface": "#131318",
              "error-container": "#93000a",
              "surface-variant": "#35343a",
              "on-background": "#e4e1e9",
              "tertiary": "#27e0a9",
              "on-primary": "#5b1b00",
              "secondary": "#d2bbff",
              "on-tertiary": "#003827",
              "on-primary-fixed": "#380d00",
              "secondary-fixed-dim": "#d2bbff",
              "on-surface-variant": "#e2bfb3",
              "outline-variant": "#594139",
              "inverse-primary": "#a83900",
              "surface-container-lowest": "#0e0e13",
              "on-tertiary-container": "#003928",
              "on-secondary-fixed": "#25005a",
              "on-primary-container": "#5c1c00",
              "inverse-on-surface": "#303036"
            },
            fontFamily: {
              "headline": ["Lexend"],
              "body": ["Inter"],
              "label": ["Inter"]
            },
            borderRadius: {"DEFAULT": "0.125rem", "lg": "0.25rem", "xl": "0.5rem", "full": "9999px"},
          },
        },
      }
    </script>
<style>
      .material-symbols-outlined {
        font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
      }
      .kinetic-glow {
        box-shadow: 0 0 20px rgba(255, 107, 44, 0.15);
      }
      .success-glow {
        box-shadow: 0 0 30px rgba(39, 224, 169, 0.2);
      }
      .custom-scrollbar::-webkit-scrollbar {
        height: 4px;
      }
      .custom-scrollbar::-webkit-scrollbar-track {
        background: #0e0e13;
      }
      .custom-scrollbar::-webkit-scrollbar-thumb {
        background: #35343a;
        border-radius: 10px;
      }
    </style>
</head>
<body class="bg-surface-container-lowest text-on-surface font-body min-h-screen">
<!-- Top Navigation Shell -->
<header class="fixed top-0 w-full z-50 bg-[#1b1b20]/60 backdrop-blur-xl flex justify-between items-center px-8 h-20 w-full">
<div class="flex items-center gap-6">
<span class="text-2xl font-black tracking-tighter text-transparent bg-clip-text bg-gradient-to-r from-[#ff6b2c] to-[#6001d1] font-headline uppercase">
                OBSIDIAN ARENA
            </span>
<div class="h-6 w-px bg-outline-variant/30"></div>
<div class="flex flex-col">
<span class="text-xs font-bold tracking-widest text-primary-container font-headline uppercase">Front Desk Check-in</span>
<span class="text-sm text-on-surface/60 font-medium">Saturday, March 28, 2026</span>
</div>
</div>
<div class="flex items-center gap-10">
<div class="flex flex-col items-end">
<span class="text-3xl font-black font-headline tracking-tight text-on-surface">6:15 AM</span>
</div>
<div class="flex items-center gap-4">
<button class="flex items-center gap-2 px-4 py-2 bg-surface-container rounded-xl hover:bg-surface-container-highest transition-colors">
<span class="text-sm font-semibold">Main Branch</span>
<span class="material-symbols-outlined text-sm">expand_more</span>
</button>
<button class="p-2 hover:bg-surface-container-highest rounded-full transition-colors">
<span class="material-symbols-outlined text-on-surface/80">settings</span>
</button>
</div>
</div>
</header>
<!-- Side Navigation Shell (Hidden on Mobile) -->
<nav class="fixed left-0 top-0 h-full w-64 z-40 bg-[#0e0e13] flex flex-col pt-24 pb-8 px-4 hidden md:flex border-r border-outline-variant/10">
<div class="mb-8 px-4">
<h3 class="text-xs font-black tracking-[0.2em] text-primary-container font-headline uppercase mb-1">DOWNTOWN</h3>
<p class="text-[10px] text-on-surface/40 uppercase tracking-widest font-bold">Elite Performance Hub</p>
</div>
<div class="space-y-1">
<a class="flex items-center gap-3 px-4 py-3 bg-gradient-to-r from-[#ff6b2c]/10 to-transparent border-l-4 border-[#ff6b2c] text-[#ffb59a] font-semibold text-sm transition-all duration-300" href="#">
<span class="material-symbols-outlined">login</span>
<span>Check-in</span>
</a>
<a class="flex items-center gap-3 px-4 py-3 text-[#e4e1e9]/40 hover:bg-[#1b1b20] hover:text-[#e4e1e9] font-semibold text-sm transition-all duration-300" href="#">
<span class="material-symbols-outlined">insights</span>
<span>Analytics</span>
</a>
<a class="flex items-center gap-3 px-4 py-3 text-[#e4e1e9]/40 hover:bg-[#1b1b20] hover:text-[#e4e1e9] font-semibold text-sm transition-all duration-300" href="#">
<span class="material-symbols-outlined">inventory_2</span>
<span>Inventory</span>
</a>
<a class="flex items-center gap-3 px-4 py-3 text-[#e4e1e9]/40 hover:bg-[#1b1b20] hover:text-[#e4e1e9] font-semibold text-sm transition-all duration-300" href="#">
<span class="material-symbols-outlined">help_outline</span>
<span>Support</span>
</a>
<a class="flex items-center gap-3 px-4 py-3 text-[#e4e1e9]/40 hover:bg-[#1b1b20] hover:text-[#e4e1e9] font-semibold text-sm transition-all duration-300" href="#">
<span class="material-symbols-outlined">settings</span>
<span>Settings</span>
</a>
</div>
<div class="mt-auto space-y-4">
<button class="w-full py-3 bg-secondary-container text-on-secondary-container rounded-xl font-bold text-xs uppercase tracking-widest hover:brightness-110 transition-all active:scale-95">
                Quick Action
            </button>
<button class="flex items-center gap-3 px-4 py-3 text-[#e4e1e9]/40 hover:text-error transition-colors w-full">
<span class="material-symbols-outlined">logout</span>
<span class="text-sm font-semibold">Logout</span>
</button>
</div>
</nav>
<!-- Main Content Canvas -->
<main class="md:ml-64 pt-28 px-8 pb-12">
<div class="max-w-6xl mx-auto space-y-10">
<!-- Search Area -->
<section class="relative group">
<span class="material-symbols-outlined absolute left-6 top-1/2 -translate-y-1/2 text-on-surface/30 text-3xl">search</span>
<input class="w-full bg-surface-container-lowest border-0 focus:ring-0 focus:border-primary-container border-b-2 border-outline-variant/20 focus:border-b-primary-container text-2xl py-8 pl-20 pr-8 rounded-2xl transition-all placeholder:text-on-surface/20 font-headline font-bold text-on-surface shadow-2xl" placeholder="Search member by name, phone, email, or ID..." type="text"/>
<div class="absolute right-6 top-1/2 -translate-y-1/2 flex items-center gap-2">
<kbd class="px-3 py-1 bg-surface-container-highest rounded text-xs font-mono text-on-surface/40">ESC to clear</kbd>
</div>
</section>
<!-- Quick Stats Strip -->
<section class="grid grid-cols-1 md:grid-cols-4 gap-6">
<div class="bg-surface-container-low p-6 rounded-2xl space-y-2 border border-outline-variant/5">
<p class="text-xs font-bold text-on-surface/40 uppercase tracking-widest">Today's Check-ins</p>
<div class="flex items-baseline gap-2">
<span class="text-4xl font-black font-headline text-tertiary">47</span>
<span class="material-symbols-outlined text-tertiary text-sm" style="font-variation-settings: 'FILL' 1;">trending_up</span>
</div>
</div>
<div class="bg-surface-container-low p-6 rounded-2xl space-y-2 border border-outline-variant/5">
<p class="text-xs font-bold text-on-surface/40 uppercase tracking-widest">Currently Inside</p>
<span class="text-4xl font-black font-headline text-on-surface">12</span>
</div>
<div class="bg-surface-container-low p-6 rounded-2xl space-y-2 border border-outline-variant/5">
<p class="text-xs font-bold text-on-surface/40 uppercase tracking-widest">Peak Hour</p>
<span class="text-xl font-bold font-headline text-secondary">6:00 AM - 8:00 AM</span>
</div>
<div class="bg-surface-container-low p-6 rounded-2xl space-y-4 border border-outline-variant/5">
<div class="flex justify-between items-center">
<p class="text-xs font-bold text-on-surface/40 uppercase tracking-widest">Capacity</p>
<span class="text-sm font-bold text-tertiary">60%</span>
</div>
<div class="h-2 w-full bg-surface-container-highest rounded-full overflow-hidden">
<div class="h-full w-[60%] bg-tertiary rounded-full"></div>
</div>
</div>
</section>
<!-- Active Check-in Card -->
<section class="flex justify-center py-4">
<div class="w-full max-w-[600px] bg-surface-container-low rounded-3xl overflow-hidden border-l-[6px] border-primary-container shadow-2xl relative">
<div class="absolute top-6 right-6 flex items-center gap-2">
<div class="w-2.5 h-2.5 bg-tertiary rounded-full animate-pulse"></div>
<span class="text-[10px] font-black tracking-widest text-tertiary uppercase">Active Match</span>
</div>
<div class="p-10 flex flex-col items-center text-center">
<div class="relative mb-6">
<div class="w-32 h-32 rounded-full overflow-hidden border-4 border-surface-container-highest bg-surface-container-lowest flex items-center justify-center text-6xl">
                                🧔
                            </div>
<div class="absolute -bottom-1 -right-1 bg-tertiary p-2 rounded-full border-4 border-surface-container-low">
<span class="material-symbols-outlined text-on-tertiary text-lg" style="font-variation-settings: 'FILL' 1;">verified</span>
</div>
</div>
<h2 class="text-4xl font-black font-headline tracking-tight mb-1">Arjun Mehta</h2>
<div class="flex items-center gap-3 mb-6">
<span class="px-3 py-1 bg-tertiary/10 text-tertiary rounded-full text-[10px] font-black uppercase tracking-tighter">Pro Plan — Active</span>
<span class="text-xs text-on-surface/40 font-medium">Last check-in: Today 6:15 AM</span>
</div>
<div class="w-full py-6 flex items-center justify-center gap-2 bg-surface-container-lowest/50 rounded-2xl border border-outline-variant/10 mb-8">
<span class="w-3 h-3 bg-tertiary rounded-full"></span>
<span class="text-lg font-bold tracking-tight text-on-surface">NOT CHECKED IN</span>
</div>
<button class="w-full h-20 bg-gradient-to-r from-tertiary to-tertiary-container text-on-tertiary-container rounded-full flex items-center justify-center gap-4 text-2xl font-black font-headline tracking-tighter hover:scale-[1.02] active:scale-95 transition-all success-glow">
<span class="material-symbols-outlined text-3xl">check_circle</span>
                            CHECK IN
                        </button>
</div>
</div>
</section>
<!-- Recent Activity Feed -->
<section class="space-y-6">
<div class="flex justify-between items-center px-2">
<h3 class="text-xl font-black font-headline tracking-tight uppercase">Recent Activity</h3>
<button class="text-sm font-bold text-primary-container flex items-center gap-1 hover:underline">
                        View All <span class="material-symbols-outlined text-sm">arrow_forward</span>
</button>
</div>
<div class="flex gap-4 overflow-x-auto pb-4 custom-scrollbar">
<!-- Activity Card 1 -->
<div class="flex-shrink-0 w-72 bg-surface-container-low p-4 rounded-2xl border border-outline-variant/5 flex items-center gap-4 hover:bg-surface-container-high transition-colors cursor-pointer">
<div class="w-12 h-12 rounded-full bg-surface-container-lowest flex items-center justify-center text-xl">👩</div>
<div class="flex-1 min-w-0">
<h4 class="text-sm font-bold truncate">Sarah Chen</h4>
<p class="text-[10px] text-on-surface/40 font-semibold">6:12 AM • Manual</p>
</div>
<span class="px-2 py-1 bg-outline-variant/20 rounded text-[8px] font-black text-on-surface/60 uppercase">Manual</span>
</div>
<!-- Activity Card 2 -->
<div class="flex-shrink-0 w-72 bg-surface-container-low p-4 rounded-2xl border border-outline-variant/5 flex items-center gap-4 hover:bg-surface-container-high transition-colors cursor-pointer">
<div class="w-12 h-12 rounded-full bg-surface-container-lowest flex items-center justify-center text-xl">🧔‍♂️</div>
<div class="flex-1 min-w-0">
<h4 class="text-sm font-bold truncate">Marcus Thorne</h4>
<p class="text-[10px] text-on-surface/40 font-semibold">6:10 AM • RFID</p>
</div>
<span class="px-2 py-1 bg-secondary-container/20 rounded text-[8px] font-black text-secondary uppercase">RFID</span>
</div>
<!-- Activity Card 3 -->
<div class="flex-shrink-0 w-72 bg-surface-container-low p-4 rounded-2xl border border-outline-variant/5 flex items-center gap-4 hover:bg-surface-container-high transition-colors cursor-pointer">
<div class="w-12 h-12 rounded-full bg-surface-container-lowest flex items-center justify-center text-xl">👱‍♀️</div>
<div class="flex-1 min-w-0">
<h4 class="text-sm font-bold truncate">Elena Rodriguez</h4>
<p class="text-[10px] text-on-surface/40 font-semibold">6:08 AM • Biometric</p>
</div>
<span class="px-2 py-1 bg-primary-container/20 rounded text-[8px] font-black text-primary uppercase">Bio</span>
</div>
<!-- Activity Card 4 -->
<div class="flex-shrink-0 w-72 bg-surface-container-low p-4 rounded-2xl border border-outline-variant/5 flex items-center gap-4 hover:bg-surface-container-high transition-colors cursor-pointer">
<div class="w-12 h-12 rounded-full bg-surface-container-lowest flex items-center justify-center text-xl">🧑‍🦱</div>
<div class="flex-1 min-w-0">
<h4 class="text-sm font-bold truncate">James Wilson</h4>
<p class="text-[10px] text-on-surface/40 font-semibold">6:05 AM • QR Code</p>
</div>
<span class="px-2 py-1 bg-tertiary-container/20 rounded text-[8px] font-black text-tertiary uppercase">QR</span>
</div>
<!-- Activity Card 5 -->
<div class="flex-shrink-0 w-72 bg-surface-container-low p-4 rounded-2xl border border-outline-variant/5 flex items-center gap-4 hover:bg-surface-container-high transition-colors cursor-pointer">
<div class="w-12 h-12 rounded-full bg-surface-container-lowest flex items-center justify-center text-xl">👨‍🦳</div>
<div class="flex-1 min-w-0">
<h4 class="text-sm font-bold truncate">Robert Miller</h4>
<p class="text-[10px] text-on-surface/40 font-semibold">6:00 AM • RFID</p>
</div>
<span class="px-2 py-1 bg-secondary-container/20 rounded text-[8px] font-black text-secondary uppercase">RFID</span>
</div>
</div>
</section>
</div>
</main>
<!-- Background Decorative Layer -->
<div class="fixed inset-0 pointer-events-none z-[-1] overflow-hidden">
<div class="absolute top-[-10%] right-[-5%] w-[600px] h-[600px] bg-primary-container/5 rounded-full blur-[120px]"></div>
<div class="absolute bottom-[-10%] left-[-5%] w-[800px] h-[800px] bg-secondary-container/5 rounded-full blur-[150px]"></div>
</div>
</body></html>


11. Brand: Break & Build — a premium modern gym.
Style: Dark mode, cinematic, luxury fitness brand aesthetic.
Fonts: Outfit (headings, bold), Inter (body text).
Color palette: Background #0A0A0F (deep dark), Cards #111118, Cards Hover #1A1A24, Elevated #16161F, Surface #1E1E2A, Text Primary #F5F5F7, Text Secondary #A1A1AA, Text Muted #71717A, Primary Orange #FF6B2C, Secondary Purple #7C3AED, Accent Green #06D6A0, Danger Red #FF4757.
Gradient: Orange-to-purple linear gradient used on hero text, CTA buttons, and featured badges.
Shadows: Deep black drop shadows on cards, orange glow on hover for primary elements.
Border radius: 12px for cards, 24px for pricing cards, full pill for buttons.
Style notes: Glassmorphism navbar with blur backdrop, smooth hover transitions (cards lift 4px), staggered fade-in animations on scroll. The website is a multi-page scrollable site with fixed top navigation.

Design a premium dark-mode MANAGER DASHBOARD for a gym called "Break & Build". This is a staff-facing admin dashboard web page with charts and widgets, NOT a poster. It's a multi-widget scrollable dashboard.

TOP BAR (dark, 64px):
Left: "🏋️ Break & Build — Manager Dashboard" in white Outfit.
Right: "Good Morning, Akshay" greeting, 🔔 notification bell, 👤 avatar.

TOP METRICS ROW (4 large cards):
Card 1: "Today's Revenue" label (muted), "₹34,500" large bold white Outfit, "+12% vs yesterday" in green small text. Small sparkline chart below (orange line going up).
Card 2: "Active Members" label, "487" large bold, "+23 this month" in green.
Card 3: "Today's Check-ins" label, "47" large bold, "Peak: 6-8 AM" in muted.
Card 4: "Class Bookings" label, "89" large bold, "72% occupancy" in muted.
Each: dark card bg, border, rounded 16px, padding 24px.

MAIN CONTENT — 2 COLUMN LAYOUT:

LEFT COLUMN (60%):
Widget 1 — REVENUE CHART:
Dark card bg, rounded 16px, padding 24px.
Title: "📈 Revenue Trend" in bold white.
Chart area: dark background, orange line chart with gradient fill below. X-axis shows dates (Mar 22-28), Y-axis shows amounts (₹0 to ₹50K). Subtle grid lines.
Toggle buttons top-right: "7D" (active, orange bg), "30D", "90D", "1Y".

Widget 2 — MEMBER GROWTH CHART:
Dark card bg, rounded 16px, padding 24px.
Title: "👥 New Members" in bold white.
Bar chart: purple gradient bars showing monthly new members. Oct: 35, Nov: 42, Dec: 28, Jan: 51, Feb: 38, Mar: 45.

Widget 3 — CHURN RISK ALERT:
Dark card bg, rounded 16px, padding 24px, orange left border.
Title: "⚠️ Churn Risk — High Priority" in bold white.
Rows of at-risk members:
"Rahul Sharma" — 82% risk — red bar — "35 days since last visit" — "Contact" orange pill button.
"Pooja Verma" — 78% risk — red bar — "28 days since last visit" — "Contact" button.
"Karan Malhotra" — 76% risk — red bar — "42 days since last visit" — "Contact" button.

RIGHT COLUMN (40%):
Widget 4 — UPCOMING CLASSES:
Dark card bg, rounded 16px, padding 24px.
Title: "📅 Upcoming Classes" in bold white.
Timeline of next classes:
"6:00 AM — Power Yoga — Rajesh — 12/20 slots" (green capacity bar at 60%).
"7:30 AM — HIIT Blast — Priya — 18/20 slots" (orange bar at 90%).
"9:00 AM — CrossFit WOD — Amit — 20/20 slots" (red bar at 100%, "Full" badge).
"10:30 AM — Zumba Dance — Neha — 8/20 slots" (green bar at 40%).

Widget 5 — RECENT ACTIVITY:
Dark card bg, rounded 16px, padding 24px.
Title: "⚡ Recent Activity" in bold white.
Feed items:
✅ "Arjun Mehta checked in" — "2 min ago"
💳 "₹2,499 payment received from Priya Sharma" — "15 min ago"
🆕 "New member registered: Karan Malhotra" — "1 hour ago"
🔄 "Amit Singh renewed Pro Plan" — "2 hours ago"
📝 "12 bookings for HIIT Blast (7:30 AM)" — "3 hours ago"

Widget 6 — QUICK ACTIONS:
Dark card bg, rounded 16px, padding 24px.
Title: "🚀 Quick Actions" in bold white.
2x2 grid of action buttons:
"+ New Member" (gradient pill)
"+ New Class" (outline pill)
"📊 View Reports" (outline pill)
"💬 Send WhatsApp" (outline pill)

BOTTOM — FOOTER (optional, minimal):
"© 2026 Break & Build. Powered by Break & Build ERP." muted, centered.

Make this a functional full-page dashboard with multiple scrollable widgets.

<!DOCTYPE html>

<html class="dark" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>Break &amp; Build — Manager Dashboard</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@100..900&amp;family=Inter:wght@100..900&amp;family=Outfit:wght@100..900&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<script id="tailwind-config">
      tailwind.config = {
        darkMode: "class",
        theme: {
          extend: {
            colors: {
              "surface-container": "#1f1f25",
              "primary": "#ffb59a",
              "inverse-surface": "#e4e1e9",
              "surface-tint": "#ffb59a",
              "surface-variant": "#35343a",
              "tertiary-container": "#00ae81",
              "inverse-on-surface": "#303036",
              "primary-fixed": "#ffdbcf",
              "secondary": "#d2bbff",
              "tertiary-fixed-dim": "#27e0a9",
              "primary-container": "#ff6b2c",
              "on-surface-variant": "#e2bfb3",
              "on-primary-fixed-variant": "#802900",
              "surface-container-lowest": "#0e0e13",
              "surface-container-low": "#1b1b20",
              "surface-container-high": "#2a292f",
              "on-tertiary": "#003827",
              "on-secondary-fixed": "#25005a",
              "on-primary-fixed": "#380d00",
              "surface-bright": "#39383e",
              "on-background": "#e4e1e9",
              "secondary-fixed": "#eaddff",
              "surface-container-highest": "#35343a",
              "tertiary-fixed": "#54fdc4",
              "on-error": "#690005",
              "on-tertiary-container": "#003928",
              "on-tertiary-fixed-variant": "#00513b",
              "outline": "#a98a7f",
              "on-secondary-fixed-variant": "#5a00c6",
              "outline-variant": "#594139",
              "secondary-container": "#6001d1",
              "primary-fixed-dim": "#ffb59a",
              "error": "#ffb4ab",
              "surface": "#131318",
              "inverse-primary": "#a83900",
              "surface-dim": "#131318",
              "on-surface": "#e4e1e9",
              "on-tertiary-fixed": "#002116",
              "tertiary": "#27e0a9",
              "background": "#131318",
              "on-secondary-container": "#c9aeff",
              "on-error-container": "#ffdad6",
              "on-secondary": "#3f008e",
              "on-primary-container": "#5c1c00",
              "error-container": "#93000a",
              "secondary-fixed-dim": "#d2bbff",
              "on-primary": "#5b1b00"
            },
            fontFamily: {
              "headline": ["Lexend", "Outfit", "sans-serif"],
              "body": ["Inter", "sans-serif"],
              "label": ["Inter", "sans-serif"]
            },
            borderRadius: {"DEFAULT": "0.125rem", "lg": "0.25rem", "xl": "0.75rem", "full": "0.75rem"},
          },
        },
      }
    </script>
<style>
        body { background-color: #0e0e13; color: #e4e1e9; font-family: 'Inter', sans-serif; }
        .glow-primary { box-shadow: 0 0 24px rgba(255, 107, 44, 0.15); }
        .glass-panel { background: rgba(53, 52, 58, 0.4); backdrop-filter: blur(12px); }
        .mask-fade-bottom { mask-image: linear-gradient(to bottom, black 70%, transparent 100%); }
    </style>
<style>
    body {
      min-height: max(884px, 100dvh);
    }
  </style>
  </head>
<body class="selection:bg-primary-container selection:text-white">
<!-- TopAppBar -->
<nav class="bg-surface_container_highest/60 backdrop-blur-xl dark:bg-[#35343a]/60 docked full-width top-0 z-50 sticky flex justify-between items-center w-full px-6 py-4 max-w-full no-border tonal-shift bg-[#35343a]">
<div class="flex items-center gap-4">
<span class="text-2xl font-black uppercase text-[#ff6b2c] dark:text-[#ffb59a] font-headline tracking-tighter">Break &amp; Build</span>
<span class="hidden md:block w-px h-6 bg-surface-variant/30"></span>
<span class="hidden md:block font-lexend font-black tracking-tighter text-on-surface dark:text-[#e4e1e9] opacity-70">Manager Dashboard</span>
</div>
<div class="flex items-center gap-6">
<div class="hidden lg:flex items-center gap-2 text-right">
<p class="text-[10px] font-bold uppercase tracking-widest text-secondary opacity-60">ADMIN SESSION</p>
<p class="text-sm font-headline font-bold">Good Morning, Akshay</p>
</div>
<button class="relative p-2 rounded-full hover:bg-[#1b1b20] transition-all duration-300 scale-95 active:scale-90 text-[#d2bbff]">
<span class="material-symbols-outlined">notifications</span>
<span class="absolute top-2 right-2 w-2 h-2 bg-primary rounded-full border-2 border-[#131318]"></span>
</button>
<div class="w-10 h-10 rounded-xl overflow-hidden border-2 border-primary-container/20 hover:scale-105 transition-transform cursor-pointer">
<img class="w-full h-full object-cover" data-alt="close-up portrait of a professional male manager with a confident expression in a sharp studio setting" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAnX0wPFr-bByniSmSBLzTlDgRSFeTBexiLP2VWgHOo5-jjSv8n9RHzENR_FBzV4B08axGdL8r_s5LgL9LmLQ6HcZjNS-4X160UGdslzS96k5lczvh_a6xf4VS-85Mh9et9y6xDJnxyVKG3npsjIKvrWcWXh9mONxWobUI7wvncG2yaJmXPnsFSplcqnUpsQB2Y9vcJTDczV11Q5HWiHc-KWA7MAW6kYHmJvLFUXH3uPrBQbvmv7aQj11dYM7aFwvFehUBBCAKCeQ4"/>
</div>
</div>
</nav>
<main class="max-w-[1600px] mx-auto px-6 pt-8 pb-32">
<!-- Top Metrics Row -->
<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-12">
<!-- Today's Revenue -->
<div class="bg-[#111118] p-6 rounded-xl border border-white/5 relative overflow-hidden group hover:border-primary/20 transition-all">
<div class="flex justify-between items-start mb-4">
<span class="text-[10px] font-bold uppercase tracking-wider text-secondary/60">Today's Revenue</span>
<span class="text-tertiary text-xs font-bold flex items-center gap-1">+12% <span class="material-symbols-outlined text-sm">trending_up</span></span>
</div>
<h3 class="text-3xl font-black font-headline tracking-tight mb-2">₹34,500</h3>
<div class="h-10 w-full mt-2 bg-gradient-to-t from-primary/10 to-transparent flex items-end">
<!-- Fake sparkline -->
<div class="flex items-end gap-1 w-full h-full opacity-60">
<div class="flex-1 bg-primary-container h-1/4 rounded-t-sm"></div>
<div class="flex-1 bg-primary-container h-2/4 rounded-t-sm"></div>
<div class="flex-1 bg-primary-container h-1/4 rounded-t-sm"></div>
<div class="flex-1 bg-primary-container h-3/4 rounded-t-sm"></div>
<div class="flex-1 bg-primary-container h-2/4 rounded-t-sm"></div>
<div class="flex-1 bg-primary-container h-5/6 rounded-t-sm"></div>
<div class="flex-1 bg-primary-container h-4/4 rounded-t-sm"></div>
</div>
</div>
</div>
<!-- Active Members -->
<div class="bg-[#111118] p-6 rounded-xl border border-white/5 hover:border-secondary/20 transition-all">
<div class="flex justify-between items-start mb-4">
<span class="text-[10px] font-bold uppercase tracking-wider text-secondary/60">Active Members</span>
<span class="text-tertiary text-xs font-bold">+23 new</span>
</div>
<h3 class="text-3xl font-black font-headline tracking-tight">487</h3>
<p class="text-xs text-on-surface-variant mt-2">Active memberships this month</p>
<div class="flex mt-4 -space-x-2">
<div class="w-8 h-8 rounded-full border-2 border-[#111118] overflow-hidden"><img class="w-full h-full object-cover" data-alt="portrait of a fit woman" src="https://lh3.googleusercontent.com/aida-public/AB6AXuCEPjBSIuEe4rKgJw1gXQE-HspaIjGN4bZvxGz2JMYbJvoZMSaRYlN9cylG0knx0gBwyKoGyCos-bsDUcrcWa_0LBhbNnMsDpIq-gPmfkxdSOV4Y0eWxxuNdus0JMNs8upGlNRWtPFQ9NfwLXaWNN06AG5UrHY-VdllfcdYKRph5IaSC8Mwx7x7GGZ_Z8HLlsQ-pEpufbSvO6EtsQxqFa7KQvfl7eZG_7qjmaiWv2v8KGFhI8nkoBuFVZm5TAlcJADWJrXORmBsdtY"/></div>
<div class="w-8 h-8 rounded-full border-2 border-[#111118] overflow-hidden"><img class="w-full h-full object-cover" data-alt="portrait of a muscular man" src="https://lh3.googleusercontent.com/aida-public/AB6AXuDapEFS7OqEsMR8b4hTi-1C6xn82EzXMF79rIipQ7Co1WeTGEHqa5UUocWvCsBmvLP5QEH7CX5AW1ga9fhXKe1yh8FXtTyoZI39Gbgw2T64l9JhyznQKHVfxGomieciesEeGG_dUmxVALXG02JaiZJEKYusgAllvvXac72f25g_UCVnSfYziu0PmnxOo8yjSNwdz0gBv4GW5rZiIgFc14rdoW4JP_ZJDmZIqTjoHIJyN6eWMs0F81L9Ar30ckGgFn2tbnE3rLaH5bU"/></div>
<div class="w-8 h-8 rounded-full border-2 border-[#111118] overflow-hidden"><img class="w-full h-full object-cover" data-alt="portrait of a young woman" src="https://lh3.googleusercontent.com/aida-public/AB6AXuD71ZLfYv4DeVFYttaWNMXW_KzrOYlTzR3ipAnOyCFXnYS4A9tAI3acx9mF90BprkVP6ezPczGusD_7dEad4EIOwrTUsIomx0cBmNRW0jZieLsGumjc_cqyRYV8QC3dbpFqBGYYITkrnqfROt3Il-hhPuEF-hr4PlK30inXyxfkcztf2cKY6JitkbCj6UIoD3GRbGRnbmL-iBUS0ffR2h8sPxVgiGh3ISuE8aQubai32rniVrQj219xwcoH0rFQSo8ucHASbME2TZ0"/></div>
<div class="w-8 h-8 rounded-full border-2 border-[#111118] bg-surface-variant flex items-center justify-center text-[10px] font-bold">+484</div>
</div>
</div>
<!-- Today's Check-ins -->
<div class="bg-[#111118] p-6 rounded-xl border border-white/5">
<div class="flex justify-between items-start mb-4">
<span class="text-[10px] font-bold uppercase tracking-wider text-secondary/60">Today's Check-ins</span>
<span class="material-symbols-outlined text-primary">sensors</span>
</div>
<h3 class="text-3xl font-black font-headline tracking-tight">47</h3>
<div class="mt-4 flex items-center gap-2">
<div class="px-2 py-0.5 rounded bg-surface-container-highest text-[10px] font-bold text-primary tracking-wider uppercase">Peak: 6-8 AM</div>
</div>
</div>
<!-- Class Bookings -->
<div class="bg-[#111118] p-6 rounded-xl border border-white/5">
<div class="flex justify-between items-start mb-4">
<span class="text-[10px] font-bold uppercase tracking-wider text-secondary/60">Class Bookings</span>
<span class="text-xs font-bold text-on-surface-variant">72% Occupancy</span>
</div>
<h3 class="text-3xl font-black font-headline tracking-tight">89</h3>
<div class="mt-4 w-full h-1.5 bg-surface-container-highest rounded-full overflow-hidden">
<div class="h-full bg-gradient-to-r from-primary to-secondary w-[72%]"></div>
</div>
</div>
</div>
<!-- Bento Grid Main Content -->
<div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
<!-- Revenue Trend (Left Column) -->
<div class="lg:col-span-8 grid grid-cols-1 gap-8">
<div class="bg-surface-container-low p-8 rounded-2xl border border-white/5 relative overflow-hidden">
<div class="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 mb-8">
<div>
<h2 class="text-xl font-headline font-black uppercase tracking-tight">Revenue Trend</h2>
<p class="text-xs text-on-surface-variant">Performance metrics across time</p>
</div>
<div class="flex p-1 bg-surface-container-lowest rounded-xl">
<button class="px-4 py-1.5 rounded-lg text-xs font-bold bg-primary-container text-white transition-all">7D</button>
<button class="px-4 py-1.5 rounded-lg text-xs font-bold text-on-surface-variant hover:text-white transition-all">30D</button>
<button class="px-4 py-1.5 rounded-lg text-xs font-bold text-on-surface-variant hover:text-white transition-all">90D</button>
</div>
</div>
<div class="aspect-[16/6] w-full flex items-end justify-between gap-1 relative">
<!-- Simulated Line Chart with Gradient Fill -->
<div class="absolute inset-0 flex items-end">
<svg class="w-full h-full" preserveaspectratio="none" viewbox="0 0 1000 100">
<defs>
<lineargradient id="chartGradient" x1="0" x2="0" y1="0" y2="1">
<stop offset="0%" stop-color="#ff6b2c" stop-opacity="0.2"></stop>
<stop offset="100%" stop-color="#ff6b2c" stop-opacity="0"></stop>
</lineargradient>
</defs>
<path d="M0 80 Q 100 20, 200 60 T 400 30 T 600 70 T 800 10 T 1000 40 L 1000 100 L 0 100 Z" fill="url(#chartGradient)"></path>
<path d="M0 80 Q 100 20, 200 60 T 400 30 T 600 70 T 800 10 T 1000 40" fill="none" stroke="#ff6b2c" stroke-width="3"></path>
</svg>
</div>
<div class="absolute bottom-0 w-full flex justify-between text-[10px] font-bold text-on-surface-variant/40 pt-4 border-t border-white/5 uppercase tracking-widest">
<span>Mon</span><span>Tue</span><span>Wed</span><span>Thu</span><span>Fri</span><span>Sat</span><span>Sun</span>
</div>
</div>
</div>
<div class="grid grid-cols-1 md:grid-cols-2 gap-8">
<!-- New Members -->
<div class="bg-surface-container-low p-8 rounded-2xl border border-white/5">
<h2 class="text-xl font-headline font-black uppercase tracking-tight mb-6">New Members</h2>
<div class="flex items-end justify-between gap-3 h-40">
<div class="w-full bg-secondary-container/20 rounded-t-lg h-[40%] relative group">
<div class="absolute inset-0 bg-secondary-container scale-x-0 group-hover:scale-x-100 transition-transform origin-bottom"></div>
</div>
<div class="w-full bg-secondary-container/20 rounded-t-lg h-[65%]"></div>
<div class="w-full bg-secondary-container/20 rounded-t-lg h-[45%]"></div>
<div class="w-full bg-secondary-container/20 rounded-t-lg h-[85%] bg-gradient-to-t from-secondary-container to-secondary"></div>
<div class="w-full bg-secondary-container/20 rounded-t-lg h-[55%]"></div>
<div class="w-full bg-secondary-container/20 rounded-t-lg h-[70%]"></div>
</div>
<div class="mt-4 flex justify-between text-[10px] font-bold text-secondary tracking-widest uppercase opacity-40">
<span>Week 1</span><span>Week 2</span><span>Week 3</span><span>Week 4</span>
</div>
</div>
<!-- Quick Actions -->
<div class="bg-surface-container-low p-8 rounded-2xl border border-white/5">
<h2 class="text-xl font-headline font-black uppercase tracking-tight mb-6">Quick Actions</h2>
<div class="grid grid-cols-2 gap-4">
<button class="flex flex-col items-center justify-center gap-3 p-4 bg-surface-container-lowest rounded-xl border border-white/5 hover:border-primary/50 transition-all scale-95 active:scale-90">
<span class="material-symbols-outlined text-primary">person_add</span>
<span class="text-[10px] font-bold uppercase tracking-wider">New Member</span>
</button>
<button class="flex flex-col items-center justify-center gap-3 p-4 bg-surface-container-lowest rounded-xl border border-white/5 hover:border-primary/50 transition-all scale-95 active:scale-90">
<span class="material-symbols-outlined text-primary">add_box</span>
<span class="text-[10px] font-bold uppercase tracking-wider">New Class</span>
</button>
<button class="flex flex-col items-center justify-center gap-3 p-4 bg-surface-container-lowest rounded-xl border border-white/5 hover:border-secondary/50 transition-all scale-95 active:scale-90">
<span class="material-symbols-outlined text-secondary">analytics</span>
<span class="text-[10px] font-bold uppercase tracking-wider">Reports</span>
</button>
<button class="flex flex-col items-center justify-center gap-3 p-4 bg-surface-container-lowest rounded-xl border border-white/5 hover:border-secondary/50 transition-all scale-95 active:scale-90">
<span class="material-symbols-outlined text-secondary">forum</span>
<span class="text-[10px] font-bold uppercase tracking-wider">WhatsApp</span>
</button>
</div>
</div>
</div>
<!-- Recent Activity -->
<div class="bg-surface-container-low p-8 rounded-2xl border border-white/5">
<div class="flex justify-between items-center mb-6">
<h2 class="text-xl font-headline font-black uppercase tracking-tight">Recent Activity</h2>
<button class="text-xs font-bold text-primary underline underline-offset-4">View All</button>
</div>
<div class="space-y-6">
<div class="flex items-center gap-4">
<div class="w-10 h-10 rounded-full bg-surface-container-highest flex items-center justify-center">
<span class="material-symbols-outlined text-primary text-xl">payments</span>
</div>
<div class="flex-1">
<p class="text-sm font-bold">Priya Saxena <span class="font-normal text-on-surface-variant">renewed Gold Membership</span></p>
<p class="text-[10px] font-bold text-on-surface-variant/50 uppercase tracking-widest mt-1">2 MINUTES AGO • ₹18,000</p>
</div>
</div>
<div class="flex items-center gap-4">
<div class="w-10 h-10 rounded-full bg-surface-container-highest flex items-center justify-center">
<span class="material-symbols-outlined text-secondary text-xl">login</span>
</div>
<div class="flex-1">
<p class="text-sm font-bold">Vikram Singh <span class="font-normal text-on-surface-variant">checked in to CrossFit</span></p>
<p class="text-[10px] font-bold text-on-surface-variant/50 uppercase tracking-widest mt-1">15 MINUTES AGO • BOX A</p>
</div>
</div>
<div class="flex items-center gap-4">
<div class="w-10 h-10 rounded-full bg-surface-container-highest flex items-center justify-center">
<span class="material-symbols-outlined text-primary text-xl">person_add</span>
</div>
<div class="flex-1">
<p class="text-sm font-bold">New Member <span class="font-normal text-on-surface-variant">Zoya Malik joined 'The Arena'</span></p>
<p class="text-[10px] font-bold text-on-surface-variant/50 uppercase tracking-widest mt-1">1 HOUR AGO • ONLINE</p>
</div>
</div>
</div>
</div>
</div>
<!-- Right Column Widgets -->
<div class="lg:col-span-4 grid grid-cols-1 gap-8">
<!-- Churn Risk Alert -->
<div class="bg-surface-container-low p-6 rounded-2xl border-l-4 border-primary shadow-2xl relative overflow-hidden">
<div class="flex items-center gap-2 mb-6">
<span class="material-symbols-outlined text-primary" style="font-variation-settings: 'FILL' 1;">warning</span>
<h2 class="text-lg font-headline font-black uppercase tracking-tight">Churn Risk Alert</h2>
</div>
<div class="space-y-4">
<div class="p-4 bg-surface-container-lowest rounded-xl border border-white/5 flex flex-col gap-3">
<div class="flex justify-between items-center">
<p class="font-bold text-sm">Rahul Sharma</p>
<span class="text-[10px] font-black text-primary px-2 py-0.5 bg-primary/10 rounded">88% RISK</span>
</div>
<div class="flex justify-between items-center text-xs">
<span class="text-on-surface-variant">Last visit: 14 days ago</span>
<button class="px-3 py-1 bg-primary text-on-primary-fixed font-black rounded-lg text-[10px] uppercase hover:scale-105 transition-transform">Contact</button>
</div>
</div>
<div class="p-4 bg-surface-container-lowest rounded-xl border border-white/5 flex flex-col gap-3 opacity-80">
<div class="flex justify-between items-center">
<p class="font-bold text-sm">Pooja Verma</p>
<span class="text-[10px] font-black text-primary px-2 py-0.5 bg-primary/10 rounded">72% RISK</span>
</div>
<div class="flex justify-between items-center text-xs">
<span class="text-on-surface-variant">Last visit: 12 days ago</span>
<button class="px-3 py-1 bg-primary text-on-primary-fixed font-black rounded-lg text-[10px] uppercase hover:scale-105 transition-transform">Contact</button>
</div>
</div>
<div class="p-4 bg-surface-container-lowest rounded-xl border border-white/5 flex flex-col gap-3 opacity-60">
<div class="flex justify-between items-center">
<p class="font-bold text-sm">Karan Malhotra</p>
<span class="text-[10px] font-black text-primary px-2 py-0.5 bg-primary/10 rounded">65% RISK</span>
</div>
<div class="flex justify-between items-center text-xs">
<span class="text-on-surface-variant">Last visit: 10 days ago</span>
<button class="px-3 py-1 bg-primary text-on-primary-fixed font-black rounded-lg text-[10px] uppercase hover:scale-105 transition-transform">Contact</button>
</div>
</div>
</div>
</div>
<!-- Upcoming Classes -->
<div class="bg-surface-container-low p-6 rounded-2xl border border-white/5">
<h2 class="text-xl font-headline font-black uppercase tracking-tight mb-6">Class Schedule</h2>
<div class="space-y-6">
<div class="relative pl-6 before:content-[''] before:absolute before:left-0 before:top-1 before:bottom-[-24px] before:w-0.5 before:bg-surface-container-highest">
<div class="absolute left-[-3px] top-1 w-2 h-2 rounded-full bg-secondary"></div>
<div class="flex justify-between items-start mb-2">
<div>
<p class="text-xs font-bold uppercase tracking-widest text-secondary">06:00 AM</p>
<h4 class="text-sm font-bold">Power Yoga</h4>
</div>
<span class="text-[10px] font-black text-on-surface-variant/50">60%</span>
</div>
<div class="w-full h-1 bg-surface-container-highest rounded-full overflow-hidden">
<div class="h-full bg-secondary w-[60%]"></div>
</div>
</div>
<div class="relative pl-6 before:content-[''] before:absolute before:left-0 before:top-1 before:bottom-[-24px] before:w-0.5 before:bg-surface-container-highest">
<div class="absolute left-[-3px] top-1 w-2 h-2 rounded-full bg-primary"></div>
<div class="flex justify-between items-start mb-2">
<div>
<p class="text-xs font-bold uppercase tracking-widest text-primary">07:30 AM</p>
<h4 class="text-sm font-bold">HIIT Circuit</h4>
</div>
<span class="text-[10px] font-black text-on-surface-variant/50">90%</span>
</div>
<div class="w-full h-1 bg-surface-container-highest rounded-full overflow-hidden">
<div class="h-full bg-primary w-[90%]"></div>
</div>
</div>
<div class="relative pl-6 before:content-[''] before:absolute before:left-0 before:top-1 before:bottom-[-24px] before:w-0.5 before:bg-surface-container-highest">
<div class="absolute left-[-3px] top-1 w-2 h-2 rounded-full bg-tertiary"></div>
<div class="flex justify-between items-start mb-2">
<div>
<p class="text-xs font-bold uppercase tracking-widest text-tertiary">09:00 AM</p>
<h4 class="text-sm font-bold">CrossFit Pro</h4>
</div>
<span class="text-[10px] font-black text-tertiary">FULL</span>
</div>
<div class="w-full h-1 bg-surface-container-highest rounded-full overflow-hidden">
<div class="h-full bg-tertiary w-full"></div>
</div>
</div>
<div class="relative pl-6">
<div class="absolute left-[-3px] top-1 w-2 h-2 rounded-full bg-surface-variant"></div>
<div class="flex justify-between items-start mb-2">
<div>
<p class="text-xs font-bold uppercase tracking-widest text-on-surface-variant/50">05:00 PM</p>
<h4 class="text-sm font-bold">Zumba Fusion</h4>
</div>
<span class="text-[10px] font-black text-on-surface-variant/50">40%</span>
</div>
<div class="w-full h-1 bg-surface-container-highest rounded-full overflow-hidden">
<div class="h-full bg-surface-variant w-[40%]"></div>
</div>
</div>
</div>
</div>
<!-- Decorative Asset -->
<div class="rounded-2xl overflow-hidden aspect-[4/3] relative group">
<img class="w-full h-full object-cover group-hover:scale-110 transition-transform duration-700" data-alt="dramatic wide shot of a high-end luxury gym interior with dark obsidian walls, orange neon lighting accents, and premium equipment" src="https://lh3.googleusercontent.com/aida-public/AB6AXuCI4iDc9AGMKhydI1eOKnTJWg7fkshYNmVxK5Dmow5yeJDt7C3-AJGtyrqyIIag2TdmdoLa3pYesaOmTSOLbQ3pHHjwNgR7HPjPw-Hfeb-13J-bAMOys6wefCAgKDLmY8CYqoOavMeKZwZYokOkcdAEA03K8tIPQgWnrN762lOaobvX9Ce6m7DQz7Lm6RtddwK6UmdWLOheTtUpVSCjTob36g0Rpkil-feh2XQa5MrgT-kUvFoYw1Ty1n1ey63Nh1JEs7ZqyJNoS0o"/>
<div class="absolute inset-0 bg-gradient-to-t from-[#0e0e13] via-transparent to-transparent"></div>
<div class="absolute bottom-6 left-6">
<p class="text-[10px] font-bold uppercase tracking-widest text-primary mb-1">Facility Status</p>
<h4 class="text-xl font-headline font-black uppercase">Main Arena: Optimal</h4>
</div>
</div>
</div>
</div>
<!-- Footer -->
<footer class="mt-24 pb-8 text-center">
<p class="text-[10px] font-bold uppercase tracking-[0.2em] text-on-surface-variant/40">© 2026 Break &amp; Build. Powered by Break &amp; Build ERP.</p>
</footer>
</main>
<!-- BottomNavBar -->
<nav class="fixed bottom-0 left-0 w-full z-50 flex justify-around items-center px-4 pb-6 pt-2 bg-[#0e0e13]/80 backdrop-blur-lg dark:bg-[#0e0e13]/80 rounded-t-3xl border-t border-[#35343a]/15 tonal-shift-only no-line-rule md:hidden">
<div class="flex flex-col items-center justify-center bg-gradient-to-r from-[#ff6b2c] to-[#6001d1] text-white rounded-xl px-4 py-2 glow-primary scale-105 transition-transform duration-200">
<span class="material-symbols-outlined">dashboard</span>
<span class="font-inter font-semibold text-[10px] tracking-[0.05em] uppercase mt-1">Overview</span>
</div>
<div class="flex flex-col items-center justify-center text-[#d2bbff] opacity-60 px-4 py-2 hover:opacity-100 transition-opacity">
<span class="material-symbols-outlined">insights</span>
<span class="font-inter font-semibold text-[10px] tracking-[0.05em] uppercase mt-1">Metrics</span>
</div>
<div class="flex flex-col items-center justify-center text-[#d2bbff] opacity-60 px-4 py-2 hover:opacity-100 transition-opacity">
<span class="material-symbols-outlined">group</span>
<span class="font-inter font-semibold text-[10px] tracking-[0.05em] uppercase mt-1">Members</span>
</div>
<div class="flex flex-col items-center justify-center text-[#d2bbff] opacity-60 px-4 py-2 hover:opacity-100 transition-opacity">
<span class="material-symbols-outlined">calendar_today</span>
<span class="font-inter font-semibold text-[10px] tracking-[0.05em] uppercase mt-1">Schedule</span>
</div>
</nav>
</body></html>


12. Brand: Break & Build — a premium modern gym.
Style: Dark mode, cinematic, luxury fitness brand aesthetic.
Fonts: Outfit (headings, bold), Inter (body text).
Color palette: Background #0A0A0F (deep dark), Cards #111118, Cards Hover #1A1A24, Elevated #16161F, Surface #1E1E2A, Text Primary #F5F5F7, Text Secondary #A1A1AA, Text Muted #71717A, Primary Orange #FF6B2C, Secondary Purple #7C3AED, Accent Green #06D6A0, Danger Red #FF4757.
Gradient: Orange-to-purple linear gradient used on hero text, CTA buttons, and featured badges.
Shadows: Deep black drop shadows on cards, orange glow on hover for primary elements.
Border radius: 12px for cards, 24px for pricing cards, full pill for buttons.
Style notes: Glassmorphism navbar with blur backdrop, smooth hover transitions (cards lift 4px), staggered fade-in animations on scroll. The website is a multi-page scrollable site with fixed top navigation.

Design a premium dark-mode MEMBER MANAGEMENT page for a gym called "Break & Build". Staff-facing admin page with data table, filters, and actions. Multi-section scrollable web page, NOT a poster.

TOP BAR (dark, 64px):
Left: "🏋️ Break & Build — Admin" in white Outfit.
Right: "Good Morning, Akshay" | 🔔 | 👤.

PAGE HEADER:
"Members" in bold white Outfit, with a "487 total" muted badge beside it.
"+ New Member" orange-to-purple gradient pill button on the right.

FILTER BAR (horizontal row, dark bg):
Search input (left): "Search members..." with magnifying glass icon.
Status filter pills: "All" (active, orange bg), "Active", "Expired", "Frozen", "Cancelled" — each a dark pill with border.
Dropdown: "All Plans ▼"
Dropdown: "All Branches ▼"
Sort: "Name ▼"
View toggle: 📋 Table (active) | 🃏 Cards

DATA TABLE:
Header row (dark elevated bg, muted uppercase, 14px): ☐ | PHOTO | NAME | PHONE | PLAN | STATUS | EXPIRY | CHECK-INS | ACTIONS
Row 1: ☐ | [small avatar circle] | "Arjun Mehta" | "+91 98765 43210" | "Pro Monthly" | green "Active" pill | "Apr 20, 2026" | "147" | 👁 ✏️ 🔄
Row 2: ☐ | [avatar] | "Priya Sharma" | "+91 91234 56789" | "Platinum" | green "Active" | "Jun 15, 2026" | "203" | 👁 ✏️ 🔄
Row 3: ☐ | [avatar] | "Rahul Sharma" | "+91 99887 76655" | "Basic Monthly" | red "Expired" pill | "Feb 28, 2026" | "42" | 👁 ✏️ 🔄
Row 4: ☐ | [avatar] | "Neha Gupta" | "+91 88776 65544" | "Pro Quarterly" | blue "Frozen" pill | "May 10, 2026" | "89" | 👁 ✏️ 🔄
Row 5: ☐ | [avatar] | "Karan Malhotra" | "+91 77665 54433" | "Basic Monthly" | red "Expired" | "Jan 15, 2026" | "15" | 👁 ✏️ 🔄
Row 6: ☐ | [avatar] | "Sneha Reddy" | "+91 66554 43322" | "Pro Monthly" | green "Active" | "Apr 05, 2026" | "167" | 👁 ✏️ 🔄
Row 7: ☐ | [avatar] | "Vikram Patel" | "+91 55443 32211" | "Platinum" | green "Active" | "Dec 20, 2026" | "312" | 👁 ✏️ 🔄
Even rows slightly lighter bg. Hover highlights.

ACTIONS COLUMN: 👁 (view) ✏️ (edit) 🔄 (renew) — small icon buttons.

PAGINATION (bottom):
"Showing 1–7 of 487 members" | ◀ Previous | 1 (active, orange) | 2 | 3 | ... | 70 | ▶ Next

BOTTOM — FOOTER (minimal): "© 2026 Break & Build" muted centered.

Make this a functional full-page admin web application.

<!DOCTYPE html>

<html class="dark" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>Break &amp; Build — Admin | Member Management</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@100..900&amp;family=Inter:wght@100..900&amp;family=Outfit:wght@100..900&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<style>
        .material-symbols-outlined {
            font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
        }
        body {
            background-color: #0e0e13;
            color: #e4e1e9;
            font-family: 'Inter', sans-serif;
        }
        .font-headline { font-family: 'Lexend', sans-serif; }
        .font-outfit { font-family: 'Outfit', sans-serif; }
        
        /* Custom scrollbar for cinema feel */
        ::-webkit-scrollbar { width: 6px; }
        ::-webkit-scrollbar-track { background: #0e0e13; }
        ::-webkit-scrollbar-thumb { background: #35343a; border-radius: 10px; }
    </style>
<script id="tailwind-config">
      tailwind.config = {
        darkMode: "class",
        theme: {
          extend: {
            colors: {
              "on-primary-fixed": "#380d00",
              "primary-fixed-dim": "#ffb59a",
              "on-surface": "#e4e1e9",
              "on-secondary": "#3f008e",
              "surface-tint": "#ffb59a",
              "error": "#ffb4ab",
              "background": "#0e0e13",
              "inverse-on-surface": "#303036",
              "surface-dim": "#131318",
              "on-background": "#e4e1e9",
              "primary": "#ffb59a",
              "surface-container-high": "#2a292f",
              "surface-container-low": "#1b1b20",
              "outline": "#a98a7f",
              "on-surface-variant": "#e2bfb3",
              "on-secondary-container": "#c9aeff",
              "error-container": "#93000a",
              "tertiary-container": "#00ae81",
              "on-tertiary": "#003827",
              "tertiary-fixed": "#54fdc4",
              "surface-container-lowest": "#0e0e13",
              "surface-container": "#1f1f25",
              "on-error-container": "#ffdad6",
              "secondary-fixed-dim": "#d2bbff",
              "outline-variant": "#594139",
              "on-primary": "#5b1b00",
              "on-tertiary-fixed-variant": "#00513b",
              "tertiary-fixed-dim": "#27e0a9",
              "secondary-fixed": "#eaddff",
              "on-secondary-fixed-variant": "#5a00c6",
              "inverse-primary": "#a83900",
              "surface-container-highest": "#35343a",
              "primary-fixed": "#ffdbcf",
              "tertiary": "#27e0a9",
              "on-primary-fixed-variant": "#802900",
              "primary-container": "#ff6b2c",
              "on-tertiary-fixed": "#002116",
              "secondary-container": "#6001d1",
              "secondary": "#d2bbff",
              "surface-bright": "#39383e",
              "inverse-surface": "#e4e1e9",
              "surface": "#131318",
              "on-primary-container": "#5c1c00",
              "on-error": "#690005",
              "surface-variant": "#35343a",
              "on-tertiary-container": "#003928",
              "on-secondary-fixed": "#25005a"
            },
            fontFamily: {
              "headline": ["Lexend"],
              "body": ["Inter"],
              "label": ["Inter"]
            },
            borderRadius: {"DEFAULT": "0.125rem", "lg": "0.25rem", "xl": "0.5rem", "full": "0.75rem"},
          },
        },
      }
    </script>
<style>
    body {
      min-height: max(884px, 100dvh);
    }
  </style>
  </head>
<body class="min-h-screen pb-24 md:pb-0 bg-surface-container-lowest text-on-surface selection:bg-primary-container selection:text-white">
<!-- TopAppBar -->
<header class="fixed top-0 w-full z-50 bg-[#0e0e13]/60 backdrop-blur-xl shadow-[0_0_24px_rgba(255,107,44,0.04)] flex justify-between items-center px-6 py-4 w-full max-w-none">
<div class="flex items-center gap-4">
<span class="text-[#ff6b2c] font-outfit font-black uppercase tracking-widest text-xl">Break &amp; Build — Admin</span>
</div>
<div class="flex items-center gap-6">
<div class="hidden md:flex items-center gap-2">
<span class="font-headline font-black tracking-tighter text-2xl uppercase text-[#ff6b2c]">Good Morning, Akshay</span>
</div>
<div class="flex items-center gap-4">
<button class="relative p-2 rounded-full hover:bg-[#35343a] transition-all duration-300 active:scale-95">
<span class="material-symbols-outlined text-[#e4e1e9] opacity-70" data-icon="notifications">notifications</span>
<span class="absolute top-2 right-2 w-2 h-2 bg-primary rounded-full"></span>
</button>
<div class="w-10 h-10 rounded-full overflow-hidden border-2 border-primary-container/30">
<img alt="Akshay Profile Picture" class="w-full h-full object-cover" data-alt="Close-up portrait of a confident young professional man with short dark hair in a stylish dark studio setting" src="https://lh3.googleusercontent.com/aida-public/AB6AXuCqGTQDwDAvBgRCT4f70MzO1ItSLpPamsqLAxrHFpD4yFquS1bVHi0K_dbykUpJsxOxmiyuCO2ha_NyptX8HVa0KFQa6qs_DM-4oIShM4QeUYb0TtNz-ysYf3oUGk3_0mqdR0oRZTkNOHmRxhViK3xfPuox9MpCFTJgf_dNljv_1KWOgiAL6zBUQGNVqS0NMN2xzazckiFtc6EhhZ8s_zd0vqnBp9Gb6ZvUkZjOSIUhYFjFZniv55uRR4e_tqDrGKnFwkRD0ZH080o"/>
</div>
</div>
</div>
</header>
<main class="pt-28 px-6 md:px-12 max-w-7xl mx-auto mb-20">
<!-- Page Header -->
<section class="flex flex-col md:flex-row md:items-end justify-between gap-6 mb-12">
<div>
<div class="flex items-center gap-4 mb-2">
<h1 class="font-outfit font-bold text-5xl tracking-tight text-white">Members</h1>
<span class="px-3 py-1 bg-surface-container-highest text-on-surface-variant text-sm font-bold rounded-full border border-outline-variant/20">487 total</span>
</div>
<p class="text-on-surface/50 font-medium">Manage your elite community of performance athletes.</p>
</div>
<button class="bg-gradient-to-br from-[#ff6b2c] to-[#6001d1] text-white px-8 py-4 rounded-xl font-bold uppercase tracking-widest flex items-center gap-3 hover:scale-105 transition-transform shadow-xl active:scale-95">
<span class="material-symbols-outlined" data-icon="add">add</span>
                New Member
            </button>
</section>
<!-- Filter Bar -->
<section class="mb-8 space-y-6">
<div class="flex flex-col lg:flex-row gap-4 items-center">
<div class="relative w-full lg:flex-1">
<span class="material-symbols-outlined absolute left-4 top-1/2 -translate-y-1/2 text-on-surface/40" data-icon="search">search</span>
<input class="w-full bg-surface-container-lowest border-none focus:ring-0 text-on-surface pl-12 pr-4 py-4 rounded-xl border-b border-transparent focus:border-primary transition-all shadow-inner" placeholder="Search by name, phone or member ID..." type="text"/>
</div>
<div class="flex gap-2 overflow-x-auto pb-2 w-full lg:w-auto no-scrollbar">
<button class="bg-primary-container text-white px-6 py-2 rounded-full font-bold whitespace-nowrap">All</button>
<button class="bg-surface-container-low text-on-surface/60 px-6 py-2 rounded-full font-bold whitespace-nowrap hover:bg-surface-container-high transition-colors border border-outline-variant/10">Active</button>
<button class="bg-surface-container-low text-on-surface/60 px-6 py-2 rounded-full font-bold whitespace-nowrap hover:bg-surface-container-high transition-colors border border-outline-variant/10">Expired</button>
<button class="bg-surface-container-low text-on-surface/60 px-6 py-2 rounded-full font-bold whitespace-nowrap hover:bg-surface-container-high transition-colors border border-outline-variant/10">Frozen</button>
<button class="bg-surface-container-low text-on-surface/60 px-6 py-2 rounded-full font-bold whitespace-nowrap hover:bg-surface-container-high transition-colors border border-outline-variant/10">Cancelled</button>
</div>
</div>
<div class="flex flex-wrap items-center justify-between gap-4 py-4 px-6 bg-surface-container-low/50 rounded-2xl">
<div class="flex gap-4">
<div class="flex items-center gap-2 group cursor-pointer">
<span class="text-xs uppercase tracking-widest text-on-surface/40 font-bold">Plans:</span>
<span class="font-bold text-on-surface flex items-center gap-1 group-hover:text-primary transition-colors">All Tiers <span class="material-symbols-outlined text-sm" data-icon="expand_more">expand_more</span></span>
</div>
<div class="flex items-center gap-2 group cursor-pointer">
<span class="text-xs uppercase tracking-widest text-on-surface/40 font-bold">Branches:</span>
<span class="font-bold text-on-surface flex items-center gap-1 group-hover:text-primary transition-colors">Downtown HQ <span class="material-symbols-outlined text-sm" data-icon="expand_more">expand_more</span></span>
</div>
</div>
<div class="flex items-center gap-2 group cursor-pointer">
<span class="text-xs uppercase tracking-widest text-on-surface/40 font-bold">Sort By:</span>
<span class="font-bold text-on-surface flex items-center gap-1 group-hover:text-primary transition-colors">Name (A-Z) <span class="material-symbols-outlined text-sm" data-icon="sort">sort</span></span>
</div>
</div>
</section>
<!-- Member Grid/List -->
<div class="grid grid-cols-1 gap-1">
<!-- Table Header (Desktop Only) -->
<div class="hidden md:grid grid-cols-12 gap-4 px-8 py-4 text-xs font-black uppercase tracking-widest text-on-surface/30">
<div class="col-span-4">Member Details</div>
<div class="col-span-2">Plan Type</div>
<div class="col-span-2">Status</div>
<div class="col-span-2 text-center">Check-ins</div>
<div class="col-span-2 text-right">Actions</div>
</div>
<!-- Member Cards -->
<div class="space-y-4">
<!-- Member 1 -->
<div class="bg-surface-container-low hover:bg-surface-container group transition-all duration-300 rounded-2xl md:grid md:grid-cols-12 items-center gap-4 px-6 py-5 md:px-8 shadow-[0_4px_20px_rgba(0,0,0,0.2)] border border-outline-variant/5">
<div class="col-span-4 flex items-center gap-4">
<div class="relative w-14 h-14 rounded-full overflow-hidden border-2 border-primary-container/20 group-hover:border-primary-container transition-colors">
<img alt="Arjun Mehta" class="w-full h-full object-cover" data-alt="Close-up cinematic headshot of a athletic young man with sharp features and determined expression, moody lighting" src="https://lh3.googleusercontent.com/aida-public/AB6AXuB-VtdwVOswKS1LGbd1hBgwtneEy4pSf3JJjbqzOGkziwPfjqPvTEkoDriHXTAQIKSfVfvHXpLNWMo3OblJc1JZ8vf4zL4Fw8FEJAPP0m1vOWZoDx9NTDqtE7Nxbvf8hjQZctt_BbDwmlM80ARyez4luaok8s7uDdgT4hUjNdK9Nq1sFTQodeFbranL5xPG4dok7DrM9el-LKjCYHd2BU1FJQWJj_iBGekzor85KTIf5kQatUt8MPGqbsuZX3rzuw6LDiqkx90DpVA"/>
</div>
<div>
<h3 class="font-bold text-white text-lg">Arjun Mehta</h3>
<p class="text-sm text-on-surface/40">+91 98765 43210</p>
</div>
</div>
<div class="col-span-2 mt-4 md:mt-0">
<span class="text-xs uppercase font-bold tracking-widest text-secondary group-hover:text-white transition-colors">Pro Monthly</span>
<p class="text-[10px] text-on-surface/30 mt-1 uppercase">Expires: 12 Oct 2026</p>
</div>
<div class="col-span-2 mt-2 md:mt-0">
<span class="px-4 py-1.5 bg-tertiary-container/10 text-tertiary-fixed-dim text-[10px] font-black uppercase tracking-widest rounded-full border border-tertiary-container/30">Active</span>
</div>
<div class="col-span-2 text-center mt-2 md:mt-0">
<span class="text-2xl font-headline font-black text-white group-hover:text-primary transition-colors">24</span>
<p class="text-[10px] text-on-surface/30 uppercase">This Month</p>
</div>
<div class="col-span-2 flex justify-end gap-2 mt-4 md:mt-0">
<button class="p-2.5 rounded-xl bg-surface-container-highest/50 text-on-surface hover:bg-primary/20 hover:text-primary transition-all active:scale-90">
<span class="material-symbols-outlined text-xl" data-icon="visibility">visibility</span>
</button>
<button class="p-2.5 rounded-xl bg-surface-container-highest/50 text-on-surface hover:bg-primary/20 hover:text-primary transition-all active:scale-90">
<span class="material-symbols-outlined text-xl" data-icon="edit">edit</span>
</button>
<button class="p-2.5 rounded-xl bg-surface-container-highest/50 text-on-surface hover:bg-secondary/20 hover:text-secondary transition-all active:scale-90">
<span class="material-symbols-outlined text-xl" data-icon="refresh">refresh</span>
</button>
</div>
</div>
<!-- Member 2 -->
<div class="bg-surface-container-low hover:bg-surface-container group transition-all duration-300 rounded-2xl md:grid md:grid-cols-12 items-center gap-4 px-6 py-5 md:px-8 shadow-[0_4px_20px_rgba(0,0,0,0.2)] border border-outline-variant/5">
<div class="col-span-4 flex items-center gap-4">
<div class="relative w-14 h-14 rounded-full overflow-hidden border-2 border-primary-container/20 group-hover:border-primary-container transition-colors">
<img alt="Priya Sharma" class="w-full h-full object-cover" data-alt="Cinematic portrait of a strong woman athlete with hair tied back, glowing skin under soft dramatic overhead lighting" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBlE57rxtQ2cD_oEJFgnT68KK2b6wJAHkyv0UJO6bf1_0xGBGBbnaFwRwrOhAFQtl6mrvW_Ad_tiEkZ9zevFN3UsMsV6x9CPm1zHlLPPtdl_mrzW41MFgvVoqoaTZ_6Vn8PSyztsdltTmMdVMZQTGtX5hCV8G-NbBzMZISLiTjg6ME1v1_7s8-Wa4GtZb2CjPq9TbfICK2PE4-dd-PtUazcgL-Fn8iw7gqeLinmABxONHs-XfbTyv4Dn87lenZ47hWp57TRS0ko19A"/>
</div>
<div>
<h3 class="font-bold text-white text-lg">Priya Sharma</h3>
<p class="text-sm text-on-surface/40">+91 88822 11100</p>
</div>
</div>
<div class="col-span-2 mt-4 md:mt-0">
<span class="text-xs uppercase font-bold tracking-widest text-primary group-hover:text-white transition-colors">Platinum Yearly</span>
<p class="text-[10px] text-on-surface/30 mt-1 uppercase">Expires: 05 Jan 2027</p>
</div>
<div class="col-span-2 mt-2 md:mt-0">
<span class="px-4 py-1.5 bg-error-container/10 text-error text-[10px] font-black uppercase tracking-widest rounded-full border border-error-container/30">Expired</span>
</div>
<div class="col-span-2 text-center mt-2 md:mt-0">
<span class="text-2xl font-headline font-black text-white group-hover:text-primary transition-colors">02</span>
<p class="text-[10px] text-on-surface/30 uppercase">This Month</p>
</div>
<div class="col-span-2 flex justify-end gap-2 mt-4 md:mt-0">
<button class="p-2.5 rounded-xl bg-surface-container-highest/50 text-on-surface hover:bg-primary/20 hover:text-primary transition-all active:scale-90">
<span class="material-symbols-outlined text-xl" data-icon="visibility">visibility</span>
</button>
<button class="p-2.5 rounded-xl bg-surface-container-highest/50 text-on-surface hover:bg-primary/20 hover:text-primary transition-all active:scale-90">
<span class="material-symbols-outlined text-xl" data-icon="edit">edit</span>
</button>
<button class="p-2.5 rounded-xl bg-primary-container text-white hover:scale-105 transition-all active:scale-90 shadow-lg">
<span class="material-symbols-outlined text-xl" data-icon="refresh">refresh</span>
</button>
</div>
</div>
<!-- Member 3 -->
<div class="bg-surface-container-low hover:bg-surface-container group transition-all duration-300 rounded-2xl md:grid md:grid-cols-12 items-center gap-4 px-6 py-5 md:px-8 shadow-[0_4px_20px_rgba(0,0,0,0.2)] border border-outline-variant/5">
<div class="col-span-4 flex items-center gap-4">
<div class="relative w-14 h-14 rounded-full overflow-hidden border-2 border-primary-container/20 group-hover:border-primary-container transition-colors">
<img alt="Vikram Singh" class="w-full h-full object-cover" data-alt="Close-up of a rugged middle-aged man with short beard, high-contrast black and white photography style with deep shadows" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAJKOs-O5Gzl0Ps5D4oU_98zy4wzVFPPE4lt9AZfJh0PxSNzAyQK7co8Nio7HiWPMBNvkI5QIe4CIwVgDubrXGaH1HoIdwlrx7EaiimoV2d8C0E6TBCIyhB_GrrqKwHJA7MK4u0s2e5776Br-V8XjVV1sjhSz_FMtYOtnsqvW-KcXd_L8Dy4AjoEWIeIbJH6QtFfZh8nV6hfFoGR0QAy3OHD3LezGHwcvDSMHY2vpVHRO-BHPO6vxxZ2l5jXRXtgsknMq9ZrofEG7Q"/>
</div>
<div>
<h3 class="font-bold text-white text-lg">Vikram Singh</h3>
<p class="text-sm text-on-surface/40">+91 77700 99911</p>
</div>
</div>
<div class="col-span-2 mt-4 md:mt-0">
<span class="text-xs uppercase font-bold tracking-widest text-secondary group-hover:text-white transition-colors">Pro Monthly</span>
<p class="text-[10px] text-on-surface/30 mt-1 uppercase">Expires: 18 Nov 2026</p>
</div>
<div class="col-span-2 mt-2 md:mt-0">
<span class="px-4 py-1.5 bg-secondary-container/10 text-secondary text-[10px] font-black uppercase tracking-widest rounded-full border border-secondary-container/30">Frozen</span>
</div>
<div class="col-span-2 text-center mt-2 md:mt-0">
<span class="text-2xl font-headline font-black text-white group-hover:text-primary transition-colors">12</span>
<p class="text-[10px] text-on-surface/30 uppercase">This Month</p>
</div>
<div class="col-span-2 flex justify-end gap-2 mt-4 md:mt-0">
<button class="p-2.5 rounded-xl bg-surface-container-highest/50 text-on-surface hover:bg-primary/20 hover:text-primary transition-all active:scale-90">
<span class="material-symbols-outlined text-xl" data-icon="visibility">visibility</span>
</button>
<button class="p-2.5 rounded-xl bg-surface-container-highest/50 text-on-surface hover:bg-primary/20 hover:text-primary transition-all active:scale-90">
<span class="material-symbols-outlined text-xl" data-icon="edit">edit</span>
</button>
<button class="p-2.5 rounded-xl bg-surface-container-highest/50 text-on-surface hover:bg-secondary/20 hover:text-secondary transition-all active:scale-90">
<span class="material-symbols-outlined text-xl" data-icon="refresh">refresh</span>
</button>
</div>
</div>
<!-- Pagination -->
<div class="flex flex-col md:flex-row items-center justify-between gap-6 pt-12 pb-8">
<p class="text-on-surface/40 text-sm font-medium">Showing <span class="text-white font-bold">1–7</span> of <span class="text-white font-bold">487</span> members</p>
<div class="flex items-center gap-2">
<button class="w-10 h-10 flex items-center justify-center rounded-xl bg-surface-container-low text-on-surface/40 hover:bg-surface-container-high transition-colors">
<span class="material-symbols-outlined" data-icon="chevron_left">chevron_left</span>
</button>
<button class="w-10 h-10 flex items-center justify-center rounded-xl bg-primary-container text-white font-bold shadow-lg shadow-primary-container/20">1</button>
<button class="w-10 h-10 flex items-center justify-center rounded-xl bg-surface-container-low text-on-surface/70 hover:bg-surface-container-high transition-colors font-bold">2</button>
<button class="w-10 h-10 flex items-center justify-center rounded-xl bg-surface-container-low text-on-surface/70 hover:bg-surface-container-high transition-colors font-bold">3</button>
<span class="text-on-surface/30 px-2 tracking-widest">...</span>
<button class="w-10 h-10 flex items-center justify-center rounded-xl bg-surface-container-low text-on-surface/70 hover:bg-surface-container-high transition-colors font-bold">48</button>
<button class="w-10 h-10 flex items-center justify-center rounded-xl bg-surface-container-low text-on-surface/40 hover:bg-surface-container-high transition-colors">
<span class="material-symbols-outlined" data-icon="chevron_right">chevron_right</span>
</button>
</div>
</div>
</div>
</div>
</main>
<!-- BottomNavBar (Mobile Only) -->
<nav class="md:hidden fixed bottom-0 left-0 w-full z-50 rounded-t-[2rem] bg-[#0e0e13]/80 backdrop-blur-lg flex justify-around items-center px-4 pb-6 pt-2 shadow-2xl">
<a class="flex flex-col items-center justify-center bg-gradient-to-br from-[#ff6b2c] to-[#6001d1] text-white rounded-xl px-5 py-2 scale-110" href="#">
<span class="material-symbols-outlined" data-icon="group" style="font-variation-settings: 'FILL' 1;">group</span>
<span class="font-label font-bold text-[10px] tracking-widest uppercase mt-1">Members</span>
</a>
<a class="flex flex-col items-center justify-center text-[#e4e1e9] opacity-40 px-5 py-2 hover:opacity-100 transition-all active:scale-90" href="#">
<span class="material-symbols-outlined" data-icon="monitoring">monitoring</span>
<span class="font-label font-bold text-[10px] tracking-widest uppercase mt-1">Analytics</span>
</a>
<a class="flex flex-col items-center justify-center text-[#e4e1e9] opacity-40 px-5 py-2 hover:opacity-100 transition-all active:scale-90" href="#">
<span class="material-symbols-outlined" data-icon="fitness_center">fitness_center</span>
<span class="font-label font-bold text-[10px] tracking-widest uppercase mt-1">Plans</span>
</a>
<a class="flex flex-col items-center justify-center text-[#e4e1e9] opacity-40 px-5 py-2 hover:opacity-100 transition-all active:scale-90" href="#">
<span class="material-symbols-outlined" data-icon="settings">settings</span>
<span class="font-label font-bold text-[10px] tracking-widest uppercase mt-1">Settings</span>
</a>
</nav>
<!-- Deskstop Sidebar Hint / Global Floating FAB (Contextual) -->
<div class="hidden md:block fixed bottom-12 right-12 z-40">
<button class="w-16 h-16 rounded-full bg-primary-container text-white shadow-2xl flex items-center justify-center hover:scale-110 active:scale-90 transition-all group overflow-hidden">
<span class="material-symbols-outlined text-3xl" data-icon="support_agent">support_agent</span>
<div class="absolute right-full mr-4 bg-surface-container-high px-4 py-2 rounded-lg text-sm font-bold opacity-0 group-hover:opacity-100 transition-opacity whitespace-nowrap pointer-events-none">Admin Support</div>
</button>
</div>
<!-- Footer -->
<footer class="py-12 border-t border-outline-variant/10 text-center">
<p class="text-on-surface/20 text-[10px] font-black uppercase tracking-[0.2em]">© 2026 Break &amp; Build — Engineered for Performance</p>
</footer>
</body></html>


13. Brand: Break & Build — a premium modern gym.
Style: Dark mode, cinematic, luxury fitness brand aesthetic.
Fonts: Outfit (headings, bold), Inter (body text).
Color palette: Background #0A0A0F (deep dark), Cards #111118, Cards Hover #1A1A24, Elevated #16161F, Surface #1E1E2A, Text Primary #F5F5F7, Text Secondary #A1A1AA, Text Muted #71717A, Primary Orange #FF6B2C, Secondary Purple #7C3AED, Accent Green #06D6A0, Danger Red #FF4757.
Gradient: Orange-to-purple linear gradient used on hero text, CTA buttons, and featured badges.
Shadows: Deep black drop shadows on cards, orange glow on hover for primary elements.
Border radius: 12px for cards, 24px for pricing cards, full pill for buttons.
Style notes: Glassmorphism navbar with blur backdrop, smooth hover transitions (cards lift 4px), staggered fade-in animations on scroll. The website is a multi-page scrollable site with fixed top navigation.

Design a premium dark-mode SETTINGS page for a gym called "Break & Build". Staff-facing admin page with sidebar navigation and settings panels. Multi-section scrollable web page, NOT a poster.

TOP BAR (dark, 64px):
Left: "🏋️ Break & Build — Settings" in white Outfit.
Right: Save notification "✓ All changes saved" in green (small).

LAYOUT — SIDEBAR + CONTENT:

LEFT SIDEBAR (240px, dark card bg, right border):
Heading: "Settings" in bold white Outfit, padding top.
Nav items:
🔵 General (active — orange text, orange left border stripe)
💬 WhatsApp Integration
💳 UPI Payments
📡 IoT Devices
🧠 Intelligence
🏢 Branches
👥 Roles & Permissions
Each nav: 44px height, muted text, hover lightens.

RIGHT — SETTINGS PANELS:

PANEL: GENERAL SETTINGS (active)
Section: "Gym Information"
Fields vertically stacked:
Label: "Gym Name" / Input: "Break & Build" (dark bg, border, rounded 12px)
Label: "Gym Logo" / Image upload area: dashed border, "Click to upload or drag and drop" with 📷 icon, showing current gradient logo.
Label: "Tagline" / Input: "Transform Your Body. Transform Your Life."
Label: "Description" / Rich text area: "More than a gym — we're a community..." (dark bg)
Label: "Default Currency" / Dropdown: "INR ▼"
Label: "Default Branch" / Dropdown: "Main Branch ▼"

Section: "Tier Selection"
Label: "Current Tier" / 3 pill options in a row:
"Basic" (dark pill, border), "Pro" (active, orange gradient pill), "Enterprise" (dark pill, border).
Description below: "Controls which integrations and features are available."

Section: "Business Hours"
Day-wise open/close time inputs:
Monday: "05:00 AM" — "11:00 PM" (dark inputs)
Tuesday: "05:00 AM" — "11:00 PM"
... (all 7 days)
Toggle: "Same hours all days" switch.

"Save General Settings" gradient pill button at the bottom, sticky.

PANEL: WHATSAPP INTEGRATION (shown as secondary example)
Toggle: "Enable WhatsApp Notifications" switch (green when on).
Label: "WhatsApp API Token" / Password field: "••••••••••••"
Label: "Phone Number ID" / Input: "1234567890"
Label: "Business Account ID" / Input: "9876543210"
"Test Connection" outline button.
"Save WhatsApp Settings" gradient pill button.

BOTTOM — FOOTER (minimal): "© 2026 Break & Build" muted centered.

Make this a functional settings page with sidebar navigation and multiple panels.

<!DOCTYPE html>

<html class="dark" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>Break &amp; Build — Settings</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@100..900&amp;family=Inter:wght@100..900&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<script id="tailwind-config">
        tailwind.config = {
            darkMode: "class",
            theme: {
                extend: {
                    colors: {
                        "surface-bright": "#39383e",
                        "error": "#ffb4ab",
                        "inverse-surface": "#e4e1e9",
                        "primary-fixed": "#ffdbcf",
                        "on-primary-container": "#5c1c00",
                        "background": "#131318",
                        "surface": "#131318",
                        "tertiary-container": "#00ae81",
                        "on-primary-fixed-variant": "#802900",
                        "on-primary-fixed": "#380d00",
                        "surface-container": "#1f1f25",
                        "on-surface-variant": "#e2bfb3",
                        "surface-container-high": "#2a292f",
                        "on-secondary-container": "#c9aeff",
                        "secondary-fixed-dim": "#d2bbff",
                        "secondary-fixed": "#eaddff",
                        "primary-fixed-dim": "#ffb59a",
                        "outline-variant": "#594139",
                        "on-primary": "#5b1b00",
                        "inverse-primary": "#a83900",
                        "error-container": "#93000a",
                        "on-tertiary-container": "#003928",
                        "secondary-container": "#6001d1",
                        "on-tertiary-fixed-variant": "#00513b",
                        "on-secondary": "#3f008e",
                        "primary-container": "#ff6b2c",
                        "inverse-on-surface": "#303036",
                        "surface-container-lowest": "#0e0e13",
                        "outline": "#a98a7f",
                        "on-surface": "#e4e1e9",
                        "primary": "#ffb59a",
                        "surface-container-highest": "#35343a",
                        "tertiary-fixed": "#54fdc4",
                        "on-error": "#690005",
                        "surface-variant": "#35343a",
                        "tertiary": "#27e0a9",
                        "secondary": "#d2bbff",
                        "tertiary-fixed-dim": "#27e0a9",
                        "surface-tint": "#ffb59a",
                        "surface-dim": "#131318",
                        "on-tertiary-fixed": "#002116",
                        "on-secondary-fixed-variant": "#5a00c6",
                        "on-error-container": "#ffdad6",
                        "surface-container-low": "#1b1b20",
                        "on-tertiary": "#003827",
                        "on-background": "#e4e1e9",
                        "on-secondary-fixed": "#25005a"
                    },
                    fontFamily: {
                        "headline": ["Lexend"],
                        "body": ["Inter"],
                        "label": ["Inter"]
                    },
                    borderRadius: {"DEFAULT": "0.125rem", "lg": "0.25rem", "xl": "0.5rem", "full": "0.75rem"},
                },
            },
        }
    </script>
<style>
        .material-symbols-outlined {
            font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
        }
        body {
            background-color: #0e0e13;
            color: #e4e1e9;
            font-family: 'Inter', sans-serif;
        }
        .glass-panel {
            background: rgba(27, 27, 32, 0.6);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.05);
        }
        .text-gradient {
            background: linear-gradient(to right, #ff6b2c, #6001d1);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .bg-gradient-primary {
            background: linear-gradient(135deg, #ff6b2c 0%, #6001d1 100%);
        }
    </style>
<style>
    body {
      min-height: max(884px, 100dvh);
    }
  </style>
  </head>
<body class="min-h-screen">
<!-- Top Navigation Bar -->
<header class="bg-[#0e0e13]/60 backdrop-blur-xl border-b border-white/5 docked full-width top-0 sticky z-50 shadow-[0_4px_30px_rgba(0,0,0,0.5)] flex justify-between items-center w-full px-6 py-4">
<div class="flex items-center gap-4">
<span class="material-symbols-outlined text-[#ff6b2c]" data-icon="menu">menu</span>
<h1 class="font-headline font-black tracking-tight text-white uppercase text-xl">🏋️ Break &amp; Build — Settings</h1>
</div>
<div class="flex items-center gap-2 bg-tertiary-container/10 px-4 py-2 rounded-full border border-tertiary-container/20">
<span class="material-symbols-outlined text-tertiary" data-icon="check_circle">check_circle</span>
<span class="text-tertiary text-sm font-semibold tracking-wide">✓ All changes saved</span>
</div>
</header>
<div class="flex">
<!-- Sidebar Navigation Drawer -->
<aside class="fixed left-0 top-0 h-screen flex flex-col bg-[#0e0e13] h-full w-80 border-r border-white/5 pt-24">
<div class="px-6 mb-8">
<h2 class="font-headline font-black text-xl text-white tracking-tight">Arena Config</h2>
</div>
<nav class="space-y-2 px-4">
<!-- General (Active) -->
<a class="bg-gradient-to-r from-[#ff6b2c] to-[#6001d1] text-white rounded-xl shadow-[0_0_15px_rgba(255,107,44,0.3)] flex items-center gap-3 p-4 font-headline font-bold text-sm tracking-wide" href="#">
<span class="material-symbols-outlined" data-icon="settings">settings</span>
                    General
                </a>
<!-- WhatsApp -->
<a class="text-[#e4e1e9]/50 hover:text-white flex items-center gap-3 p-4 font-headline font-bold text-sm tracking-wide hover:bg-white/5 rounded-xl transition-all hover:translate-x-1 duration-200" href="#">
<span class="material-symbols-outlined" data-icon="chat">chat</span>
                    WhatsApp
                </a>
<!-- UPI -->
<a class="text-[#e4e1e9]/50 hover:text-white flex items-center gap-3 p-4 font-headline font-bold text-sm tracking-wide hover:bg-white/5 rounded-xl transition-all hover:translate-x-1 duration-200" href="#">
<span class="material-symbols-outlined" data-icon="payments">payments</span>
                    UPI
                </a>
<!-- IoT -->
<a class="text-[#e4e1e9]/50 hover:text-white flex items-center gap-3 p-4 font-headline font-bold text-sm tracking-wide hover:bg-white/5 rounded-xl transition-all hover:translate-x-1 duration-200" href="#">
<span class="material-symbols-outlined" data-icon="sensors">sensors</span>
                    IoT
                </a>
<!-- Intelligence -->
<a class="text-[#e4e1e9]/50 hover:text-white flex items-center gap-3 p-4 font-headline font-bold text-sm tracking-wide hover:bg-white/5 rounded-xl transition-all hover:translate-x-1 duration-200" href="#">
<span class="material-symbols-outlined" data-icon="psychology">psychology</span>
                    Intelligence
                </a>
<!-- Branches -->
<a class="text-[#e4e1e9]/50 hover:text-white flex items-center gap-3 p-4 font-headline font-bold text-sm tracking-wide hover:bg-white/5 rounded-xl transition-all hover:translate-x-1 duration-200" href="#">
<span class="material-symbols-outlined" data-icon="account_tree">account_tree</span>
                    Branches
                </a>
<!-- Roles -->
<a class="text-[#e4e1e9]/50 hover:text-white flex items-center gap-3 p-4 font-headline font-bold text-sm tracking-wide hover:bg-white/5 rounded-xl transition-all hover:translate-x-1 duration-200" href="#">
<span class="material-symbols-outlined" data-icon="lock_person">lock_person</span>
                    Roles
                </a>
</nav>
</aside>
<!-- Main Content Area -->
<main class="ml-80 flex-1 p-12 pb-32">
<div class="max-w-4xl mx-auto space-y-12">
<!-- Section Header -->
<header>
<h2 class="font-headline font-black text-4xl text-white tracking-tighter uppercase mb-2">General Settings</h2>
<p class="text-on-surface-variant font-body">Configure your gym's core identity and operational parameters.</p>
</header>
<!-- Gym Information Section -->
<section class="space-y-6">
<div class="flex items-center gap-3 mb-4">
<span class="w-1 h-6 bg-[#ff6b2c] rounded-full"></span>
<h3 class="font-headline font-bold text-xl text-white">Gym Information</h3>
</div>
<div class="bg-surface-container-low p-8 rounded-2xl border border-white/5 space-y-8">
<div class="grid grid-cols-1 md:grid-cols-2 gap-8">
<div class="space-y-2">
<label class="text-xs font-bold uppercase tracking-widest text-[#ffb59a]">Gym Name</label>
<input class="w-full bg-surface-container-lowest border-none border-b border-white/10 text-on-surface focus:ring-0 focus:border-[#ff6b2c] transition-colors p-3 rounded-lg" type="text" value="Break &amp; Build"/>
</div>
<div class="space-y-2">
<label class="text-xs font-bold uppercase tracking-widest text-[#ffb59a]">Logo Upload</label>
<div class="w-full h-12 bg-surface-container-lowest border-2 border-dashed border-outline-variant/30 rounded-lg flex items-center justify-center cursor-pointer hover:border-[#ff6b2c] transition-all group">
<span class="material-symbols-outlined text-outline group-hover:text-[#ff6b2c]" data-icon="photo_camera">photo_camera</span>
<span class="ml-2 text-sm text-outline group-hover:text-white">Upload Brand Mark</span>
</div>
</div>
</div>
<div class="space-y-2">
<label class="text-xs font-bold uppercase tracking-widest text-[#ffb59a]">Tagline</label>
<input class="w-full bg-surface-container-lowest border-none border-b border-white/10 text-on-surface focus:ring-0 focus:border-[#ff6b2c] transition-colors p-3 rounded-lg" placeholder="e.g. Forge Your Best Self" type="text"/>
</div>
<div class="space-y-2">
<label class="text-xs font-bold uppercase tracking-widest text-[#ffb59a]">Description</label>
<div class="bg-surface-container-lowest rounded-lg p-4 min-h-[120px] border-b border-white/10 focus-within:border-[#ff6b2c] transition-colors">
<p class="text-on-surface-variant text-sm italic">Elite performance training facility focusing on progressive overload and holistic recovery.</p>
</div>
</div>
<div class="grid grid-cols-1 md:grid-cols-2 gap-8">
<div class="space-y-2">
<label class="text-xs font-bold uppercase tracking-widest text-[#ffb59a]">Default Currency</label>
<select class="w-full bg-surface-container-lowest border-none border-b border-white/10 text-on-surface focus:ring-0 focus:border-[#ff6b2c] transition-colors p-3 rounded-lg">
<option selected="">INR</option>
<option>USD</option>
<option>EUR</option>
</select>
</div>
<div class="space-y-2">
<label class="text-xs font-bold uppercase tracking-widest text-[#ffb59a]">Default Branch</label>
<select class="w-full bg-surface-container-lowest border-none border-b border-white/10 text-on-surface focus:ring-0 focus:border-[#ff6b2c] transition-colors p-3 rounded-lg">
<option selected="">Main Branch</option>
<option>North Wing</option>
<option>South Performance Center</option>
</select>
</div>
</div>
</div>
</section>
<!-- Tier Selection Section -->
<section class="space-y-6">
<div class="flex items-center gap-3 mb-4">
<span class="w-1 h-6 bg-secondary-container rounded-full"></span>
<h3 class="font-headline font-bold text-xl text-white">Tier Selection</h3>
</div>
<div class="flex flex-wrap gap-4">
<button class="px-8 py-3 rounded-full border border-white/10 text-on-surface-variant hover:border-white/30 transition-all font-bold">Basic</button>
<button class="px-8 py-3 rounded-full bg-gradient-primary text-white shadow-[0_0_20px_rgba(255,107,44,0.4)] font-bold">Pro</button>
<button class="px-8 py-3 rounded-full border border-white/10 text-on-surface-variant hover:border-white/30 transition-all font-bold">Enterprise</button>
</div>
</section>
<!-- Business Hours Section -->
<section class="space-y-6">
<div class="flex justify-between items-center mb-4">
<div class="flex items-center gap-3">
<span class="w-1 h-6 bg-tertiary rounded-full"></span>
<h3 class="font-headline font-bold text-xl text-white">Business Hours</h3>
</div>
<div class="flex items-center gap-3">
<span class="text-sm font-bold tracking-tight text-on-surface-variant">Same hours all days</span>
<div class="w-12 h-6 bg-surface-container-highest rounded-full p-1 cursor-pointer">
<div class="w-4 h-4 bg-[#ff6b2c] rounded-full translate-x-6 transition-transform"></div>
</div>
</div>
</div>
<div class="bg-surface-container-low p-8 rounded-2xl border border-white/5 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
<!-- Monday (Representing all) -->
<div class="bg-surface-container-lowest p-4 rounded-xl space-y-3">
<h4 class="text-xs font-black text-[#ff6b2c] uppercase tracking-tighter">Mon — Sun</h4>
<div class="flex items-center justify-between gap-4">
<div class="space-y-1">
<span class="text-[10px] text-outline uppercase font-bold">Open</span>
<input class="bg-transparent border-none text-white font-bold text-sm w-full p-0 focus:ring-0" type="text" value="05:00 AM"/>
</div>
<span class="material-symbols-outlined text-outline" data-icon="arrow_forward">arrow_forward</span>
<div class="space-y-1">
<span class="text-[10px] text-outline uppercase font-bold">Close</span>
<input class="bg-transparent border-none text-white font-bold text-sm w-full p-0 focus:ring-0" type="text" value="11:00 PM"/>
</div>
</div>
</div>
<!-- Visual indicator of bulk edit -->
<div class="col-span-1 md:col-span-2 lg:col-span-2 flex items-center justify-center opacity-40 select-none">
<p class="text-xs italic tracking-widest text-outline">Synchronized globally</p>
</div>
</div>
</section>
<!-- Visual Separator Image -->
<div class="w-full h-48 rounded-3xl overflow-hidden relative group">
<img alt="Gym interior" class="w-full h-full object-cover grayscale opacity-40 group-hover:grayscale-0 group-hover:opacity-60 transition-all duration-700" data-alt="cinematic wide shot of a modern dark luxury gym interior with orange neon lighting accents and premium equipment" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBrWpdO-lJisP2qDzC714jj7gEANMwEhp7aW-RvXB1F13MSc_6bAvT9YJZHzIschZACnTQzLqFLSe2jId5doJ3EFwN5VL0HZQ0AF4B0LiLWY8dsiRSO1bHSGZKfbTWsqlKh-83YDES4nAQbNzxVPyMsRDQCW6c6tcyDF-GoEjgtCL0Ou-PU2hAzs7BTDlKFG0bXgDm-lv2jT6x-swUh3xvIW6qaSJFEvNHPS_8gJWDCi1gO3f4UfmxYN9Naj7cVxKFDxOUiD6YIDWU"/>
<div class="absolute inset-0 bg-gradient-to-t from-[#0e0e13] to-transparent"></div>
<div class="absolute bottom-6 left-8">
<span class="font-headline font-black text-2xl text-white">THE ARENA</span>
</div>
</div>
<footer class="pt-12 pb-8 text-center">
<p class="font-body text-xs text-outline uppercase tracking-[0.2em]">© 2026 Break &amp; Build — Performance Engineered</p>
</footer>
</div>
</main>
</div>
<!-- Sticky Save Button -->
<div class="fixed bottom-8 left-1/2 -translate-x-1/2 md:left-auto md:right-12 md:translate-x-0 z-[60]">
<button class="bg-gradient-primary px-10 py-4 rounded-full text-white font-headline font-black text-sm tracking-widest shadow-[0_10px_40px_rgba(255,107,44,0.5)] active:scale-95 transition-all flex items-center gap-3">
<span class="material-symbols-outlined" data-icon="save" data-weight="fill" style="font-variation-settings: 'FILL' 1;">save</span>
            SAVE GENERAL SETTINGS
        </button>
</div>
</body></html>


14. Brand: Break & Build — a premium modern gym.
Style: Dark mode, cinematic, luxury fitness brand aesthetic.
Fonts: Outfit (headings, bold), Inter (body text).
Color palette: Background #0A0A0F (deep dark), Cards #111118, Cards Hover #1A1A24, Elevated #16161F, Surface #1E1E2A, Text Primary #F5F5F7, Text Secondary #A1A1AA, Text Muted #71717A, Primary Orange #FF6B2C, Secondary Purple #7C3AED, Accent Green #06D6A0, Danger Red #FF4757.
Gradient: Orange-to-purple linear gradient used on hero text, CTA buttons, and featured badges.
Shadows: Deep black drop shadows on cards, orange glow on hover for primary elements.
Border radius: 12px for cards, 24px for pricing cards, full pill for buttons.
Style notes: Glassmorphism navbar with blur backdrop, smooth hover transitions (cards lift 4px), staggered fade-in animations on scroll. The website is a multi-page scrollable site with fixed top navigation.

Design a premium dark-mode gym website GALLERY page for "Break & Build" gym. Multi-section scrollable website page showcasing gym photos, NOT a poster.

TOP NAVIGATION BAR (same fixed glassmorphism navbar):
Brand icon + "Break & Build" | Home, Plans, Classes, Trainers, About, Contact | "Login" gradient pill.

SECTION 1 — PAGE HEADER (dark with orange glow):
Heading: "Our Facility" with "Facility" in gradient.
Subtitle: "Take a look inside Break & Build — 10,000+ sq ft of premium fitness space designed to inspire your best performance."

SECTION 2 — FILTER TABS (horizontal pill tabs):
"All" (active, gradient bg), "Equipment", "Classes", "Transformations", "Events"

SECTION 3 — IMAGE GRID (masonry or justified grid, responsive):
Image 1: Large — Olympic lifting platform area. Dark gym with dramatic overhead lighting, Olympic platforms, bumper plates racked neatly. Rounded 12px corners.
Image 2: Medium — Cardio zone. Rows of treadmills and ellipticals with individual screens. Blue LED ambient lighting.
Image 3: Medium — Yoga studio. Wooden floor, floor-to-ceiling mirrors, natural light from large windows, yoga mats laid out.
Image 4: Small — Free weights area. Dumbbell racks from 5kg to 50kg, mirrors, dark industrial aesthetic.
Image 5: Small — Functional training zone. Battle ropes, plyo boxes, kettlebells, TRX rigs.
Image 6: Large — Group class in session. 20 people doing HIIT, trainer leading at front, high energy.
Image 7: Medium — Locker room. Premium wood-finish lockers, clean white towels, modern lighting.
Image 8: Small — Protein shake bar. Small counter with blender bottles, menu board on wall.
Image 9: Medium — Reception/lobby. Clean modern desk, brand logo on wall behind, member checking in at tablet.
Image 10: Small — Steam/sauna area. Tiled steam room with soft lighting.

Each image: rounded 12px, hover zoom slight (scale 1.05) + dark overlay with caption text.
All images have placeholder content descriptions (use fitness/gym stock imagery style).
Some images span 2 grid columns for visual variety.

BOTTOM — FOOTER (same 4-column layout):
Brand, Quick Links, Members, Contact + copyright bar.

Make this a fully scrollable multi-section website page.

<!DOCTYPE html>

<html class="dark" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>Gallery | BREAK &amp; BUILD</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;600;800;900&amp;family=Inter:wght@400;500;600&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<script id="tailwind-config">
      tailwind.config = {
        darkMode: "class",
        theme: {
          extend: {
            colors: {
              "surface-container": "#1f1f25",
              "primary-fixed-dim": "#ffb59a",
              "surface-container-highest": "#35343a",
              "on-surface": "#e4e1e9",
              "tertiary-fixed-dim": "#27e0a9",
              "surface-container-low": "#1b1b20",
              "surface-bright": "#39383e",
              "surface-container-high": "#2a292f",
              "surface": "#131318",
              "surface-tint": "#ffb59a",
              "inverse-primary": "#a83900",
              "error-container": "#93000a",
              "tertiary-container": "#00ae81",
              "primary-fixed": "#ffdbcf",
              "on-primary-container": "#5c1c00",
              "outline-variant": "#594139",
              "on-secondary-container": "#c9aeff",
              "background": "#131318",
              "primary-container": "#ff6b2c",
              "secondary": "#d2bbff",
              "secondary-fixed-dim": "#d2bbff",
              "on-secondary": "#3f008e",
              "on-error": "#690005",
              "on-error-container": "#ffdad6",
              "on-tertiary-fixed-variant": "#00513b",
              "on-secondary-fixed": "#25005a",
              "on-tertiary-container": "#003928",
              "on-tertiary": "#003827",
              "on-tertiary-fixed": "#002116",
              "surface-variant": "#35343a",
              "surface-container-lowest": "#0e0e13",
              "secondary-container": "#6001d1",
              "on-primary-fixed": "#380d00",
              "secondary-fixed": "#eaddff",
              "primary": "#ffb59a",
              "inverse-on-surface": "#303036",
              "tertiary-fixed": "#54fdc4",
              "on-background": "#e4e1e9",
              "error": "#ffb4ab",
              "on-primary": "#5b1b00",
              "on-surface-variant": "#e2bfb3",
              "inverse-surface": "#e4e1e9",
              "on-primary-fixed-variant": "#802900",
              "tertiary": "#27e0a9",
              "surface-dim": "#131318",
              "outline": "#a98a7f",
              "on-secondary-fixed-variant": "#5a00c6"
            },
            fontFamily: {
              "headline": ["Lexend"],
              "body": ["Inter"],
              "label": ["Inter"]
            },
            borderRadius: {"DEFAULT": "0.125rem", "lg": "0.25rem", "xl": "0.5rem", "full": "0.75rem"},
          },
        },
      }
    </script>
<style>
        .material-symbols-outlined {
            font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
        }
        .glass-nav {
            background: rgba(14, 14, 19, 0.6);
            backdrop-filter: blur(12px);
        }
        .text-gradient {
            background: linear-gradient(to right, #ffb59a, #d2bbff);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .bg-gradient-primary {
            background: linear-gradient(135deg, #ff6b2c, #6001d1);
        }
        .no-scrollbar::-webkit-scrollbar {
            display: none;
        }
        .image-overlay {
            background: linear-gradient(to top, rgba(19, 19, 24, 0.9), transparent);
        }
    </style>
<style>
    body {
      min-height: max(884px, 100dvh);
    }
  </style>
  </head>
<body class="bg-background text-on-surface font-body selection:bg-primary selection:text-on-primary">
<!-- TopAppBar -->
<nav class="fixed top-0 w-full z-50 glass-nav border-b border-white/5">
<div class="flex justify-between items-center px-8 h-20 w-full max-w-screen-2xl mx-auto">
<div class="flex items-center gap-3">
<span class="material-symbols-outlined text-orange-400 text-3xl">fitness_center</span>
<span class="text-2xl font-black text-transparent bg-clip-text bg-gradient-to-r from-[#ffb59a] to-[#d2bbff] font-headline tracking-tighter uppercase">BREAK &amp; BUILD</span>
</div>
<div class="hidden md:flex items-center gap-8 font-label text-sm font-semibold tracking-wide uppercase">
<a class="text-zinc-400 hover:text-white transition-colors" href="#">Home</a>
<a class="text-zinc-400 hover:text-white transition-colors" href="#">Plans</a>
<a class="text-zinc-400 hover:text-white transition-colors" href="#">Classes</a>
<a class="text-zinc-400 hover:text-white transition-colors" href="#">Trainers</a>
<a class="text-zinc-400 hover:text-white transition-colors" href="#">About</a>
<a class="text-zinc-400 hover:text-white transition-colors" href="#">Contact</a>
</div>
<div class="flex items-center gap-4">
<button class="hidden md:block px-6 py-2.5 rounded-xl bg-gradient-primary text-white font-bold text-sm uppercase tracking-wider hover:opacity-90 transition-all active:scale-95">
                    Login
                </button>
<span class="material-symbols-outlined text-white md:hidden cursor-pointer">menu</span>
</div>
</div>
</nav>
<main class="pt-20">
<!-- Section 1: Page Header -->
<section class="relative pt-32 pb-20 px-8 overflow-hidden">
<div class="absolute top-0 left-1/2 -translate-x-1/2 w-full max-w-4xl h-96 bg-primary/10 blur-[120px] rounded-full pointer-events-none"></div>
<div class="max-w-7xl mx-auto text-center relative z-10">
<h1 class="font-headline font-black text-6xl md:text-8xl tracking-tighter uppercase mb-6 leading-none">
                    Our <span class="text-gradient">Facility</span>
</h1>
<p class="max-w-2xl mx-auto text-zinc-400 text-lg md:text-xl font-medium leading-relaxed">
                    Take a look inside Break &amp; Build — 10,000+ sq ft of premium fitness space designed to inspire your best performance.
                </p>
</div>
</section>
<!-- Section 2: Filter Tabs -->
<section class="px-8 pb-12">
<div class="max-w-7xl mx-auto">
<div class="flex items-center gap-3 overflow-x-auto no-scrollbar pb-4">
<button class="px-8 py-3 rounded-full bg-gradient-primary text-white font-bold text-sm uppercase tracking-widest whitespace-nowrap shadow-[0_0_20px_rgba(255,107,44,0.2)]">All</button>
<button class="px-8 py-3 rounded-full bg-surface-container-low text-zinc-400 hover:text-white font-bold text-sm uppercase tracking-widest whitespace-nowrap transition-colors">Equipment</button>
<button class="px-8 py-3 rounded-full bg-surface-container-low text-zinc-400 hover:text-white font-bold text-sm uppercase tracking-widest whitespace-nowrap transition-colors">Classes</button>
<button class="px-8 py-3 rounded-full bg-surface-container-low text-zinc-400 hover:text-white font-bold text-sm uppercase tracking-widest whitespace-nowrap transition-colors">Transformations</button>
<button class="px-8 py-3 rounded-full bg-surface-container-low text-zinc-400 hover:text-white font-bold text-sm uppercase tracking-widest whitespace-nowrap transition-colors">Events</button>
</div>
</div>
</section>
<!-- Section 3: Image Grid -->
<section class="px-8 pb-32">
<div class="max-w-7xl mx-auto">
<div class="grid grid-cols-1 md:grid-cols-12 gap-6 auto-rows-[300px]">
<!-- Image 1: Olympic Lifting -->
<div class="md:col-span-8 md:row-span-2 group relative overflow-hidden rounded-xl bg-surface-container-low">
<img alt="Olympic Lifting Area" class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" data-alt="dramatic wide angle of professional olympic lifting platforms in a dark luxury gym with precise spotlighting and bumper plates" src="https://lh3.googleusercontent.com/aida-public/AB6AXuCHn3vu2SNl5sEpMgpItLOts8wf3sUlCak-W09KxUAodyHC_exnDUdFTj_QUrgDnX-Q5cTpJJyb7BNWA3wPzJVeqn3isLL2HhoBUnJrUZ9ZDl1QAnPes4dOilp6m455TFfXTXNw9yJ_fjMjVuBsuHhsiRiUp28iNGDzo_G5qxIzs9sINdnQHq4cmvylmtdZ1Nr-xrTES9bDRooK5lQHVXqUV7FWrWwb4LnsBi1hR3pC_R7Wh-xIG4684jEg7Nu-wi90b4aTQ7iPE9Y"/>
<div class="absolute inset-0 image-overlay opacity-0 group-hover:opacity-100 transition-opacity duration-500 flex flex-col justify-end p-8">
<span class="text-primary font-bold tracking-widest uppercase text-xs mb-2">Power Zone</span>
<h3 class="text-white font-headline font-extrabold text-2xl uppercase italic">Olympic Lifting Platforms</h3>
</div>
</div>
<!-- Image 2: Cardio Zone -->
<div class="md:col-span-4 md:row-span-1 group relative overflow-hidden rounded-xl bg-surface-container-low">
<img alt="Cardio Zone" class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" data-alt="modern cardio rows of high-end treadmills in a sleek gym environment with vibrant blue ambient led lighting accents" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBmXZ6j-S9tr8C-_Z9JjzUFow40M982ms4U7yJ1g995735ITUTVJgGBX_W7GHVb38IvE__cgqvVw_01FxHELP0WG9N2jPSmxqRFmT-N6JndzmDjw85eyjW0LzdQb1IvY598jN2FJW-mXCQ5udmjJrCZ12SeTAzloZbvvjgRSc1Me07z-OrYcFusY85-hE6OPCAaye-ZFnd3oeIY9XroVa37tNrK9QoCOeIeygVfOOkqVWL_QROP-sjsqNnXlNn2vW9HpbsUM3_AhCg"/>
<div class="absolute inset-0 image-overlay opacity-0 group-hover:opacity-100 transition-opacity duration-500 flex flex-col justify-end p-6">
<h3 class="text-white font-headline font-extrabold text-xl uppercase italic">Endurance Suite</h3>
</div>
</div>
<!-- Image 3: Yoga Studio -->
<div class="md:col-span-4 md:row-span-1 group relative overflow-hidden rounded-xl bg-surface-container-low">
<img alt="Yoga Studio" class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" data-alt="minimalist yoga studio with light wood flooring large wall mirrors and serene natural sunlight streaming through high windows" src="https://lh3.googleusercontent.com/aida-public/AB6AXuADyPVuo2gNCddJqjab45r2y8mmdw13IQpqOxgZmZzSxmi8-Uyk0BQpkdOQKgJDw_5nel9NUK6cjlshAHo9F-nEVpZgxEWYEy3SpF81mia-oDhOpczfTB7vpgfPThTxCk1RqGrbB8kp6R7jK5JIgzOmLmlSVkaA0vr5-jCTukSVa7yA96VZqduFcPGWRwVuS0Wl2jZ-0w4vCRC-BxReM8xU4G7GNP6aimmHv2R9cjTyR-bXJbyHZBaf-quB2RzE3MK0ayyJs12rD3U"/>
<div class="absolute inset-0 image-overlay opacity-0 group-hover:opacity-100 transition-opacity duration-500 flex flex-col justify-end p-6">
<h3 class="text-white font-headline font-extrabold text-xl uppercase italic">The Flow Studio</h3>
</div>
</div>
<!-- Image 4: Free Weights -->
<div class="md:col-span-3 md:row-span-1 group relative overflow-hidden rounded-xl bg-surface-container-low">
<img alt="Free Weights" class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" data-alt="industrial style gym free weight section with extensive rows of heavy dumbbells and dark metal accents" src="https://lh3.googleusercontent.com/aida-public/AB6AXuC2_zqQLkBNTenZuBccdqvEU0ex9cpJg5BzNZdqjmhnQprbdieAZ8EMeuMnIRNc0eERQGZHRv6v8KFEGD7tb4muHfkADnFFhKliQpn8uhLJM_KLE3t3xUP5lVuq_PJ6jAbPf-LkcJZwiYveFFs_MBwroTBxGF-LdpsilISFATQutgTnDg2gCm2DwObP2ovRi36w8DUlqv2FHb1dLpa1KRWMNNBFbpy6MTZHY7Z0Kxd4b-JMUKIUvsVWuBnbWbiK21h4KAFLouC1O2Q"/>
<div class="absolute inset-0 image-overlay opacity-0 group-hover:opacity-100 transition-opacity duration-500 flex flex-col justify-end p-6">
<h3 class="text-white font-headline font-bold text-lg uppercase italic">Iron Sanctuary</h3>
</div>
</div>
<!-- Image 5: Functional Zone -->
<div class="md:col-span-3 md:row-span-1 group relative overflow-hidden rounded-xl bg-surface-container-low">
<img alt="Functional Training" class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" data-alt="functional fitness area with battle ropes turf flooring and trx rigs in an atmospheric dark gym setting" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAon67Yt9h6IgUPlCB-QoHsQ8Kjs8bTJjOQsaTry6qEr3k1jjuK2ULqmAojtetWzGKxMPrOChufKlMrwfmAVAukpw90gIlmjwIRf1QWsIjd9AXCJc_PyfpoX4hdEmDG6KQZajuPsLpeAuppcs1bHudXzcSWNOzFRzfnGjfTUOtkWbkVfAhPrh0MVaUVAuT-GnPXDhxUWqwK1llUxQOos3g-2AHQTNxW-ZVY6VO1EKiU94TjeNnS74RCAsUkOHzbvqFEdTq6FrhoNVI"/>
<div class="absolute inset-0 image-overlay opacity-0 group-hover:opacity-100 transition-opacity duration-500 flex flex-col justify-end p-6">
<h3 class="text-white font-headline font-bold text-lg uppercase italic">Kinetic Zone</h3>
</div>
</div>
<!-- Image 6: Group Class -->
<div class="md:col-span-6 md:row-span-2 group relative overflow-hidden rounded-xl bg-surface-container-low">
<img alt="Group Class" class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" data-alt="energetic group hiit class in progress with many people exercising in synchronization under moody dramatic gym lighting" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAjmO-pCm1yYikVr7UjtWtaxIp66KXKHqXrUsyNaK0-r-t0Y2sYASiVjKeNXT3P3aC5YkwcuMn5tqxsGH1D5ATfskS1ZK6rPb3aSTs3VuIbACJaRHeSOdz9vXUi8-_Zh1_pWlrCGq1-mTxvwSHGsVNJpP_vmj2u-5FRDKODDt6lJtGHHTb0-x_QMiPZ1WxfJXRnkXNwqYibupe5jjZgSIkrKn1ym4sxEPgRgdlcUMtgj29do8vrBtcwn74MKYbb7zus41MCHXqK6_8"/>
<div class="absolute inset-0 image-overlay opacity-0 group-hover:opacity-100 transition-opacity duration-500 flex flex-col justify-end p-8">
<span class="text-secondary font-bold tracking-widest uppercase text-xs mb-2">Live Session</span>
<h3 class="text-white font-headline font-extrabold text-2xl uppercase italic">Arena HIIT Classes</h3>
</div>
</div>
<!-- Image 7: Locker Room -->
<div class="md:col-span-6 md:row-span-1 group relative overflow-hidden rounded-xl bg-surface-container-low">
<img alt="Locker Room" class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" data-alt="upscale locker room with premium dark wood finish lockers clean white towels and warm moody interior lighting" src="https://lh3.googleusercontent.com/aida-public/AB6AXuCPmtwedro-kW0eZDQcqNJBHhbuK6MjKrOuxyMzmhxh78rzx4oJvX5a55iFwtCBirxCyhS9S9CLlst_h1V1bbxgohA0xaPT1DWVrrMS3jpRAYkCxRN6QQqtN7CjwOmqUuumE-dHDJEAWEgOmLRfThQnEe9JT05ZVP-CAj9aZnKdevFCMSkYVa6vQ0vqeq1paVGBNy7DEuyYSQVrE4u0M2xrRMLFoRvjW1aXl2O5dhDyoHVFutA3ytDlgG-U5cL9IbKRdx9ZLGWZQzY"/>
<div class="absolute inset-0 image-overlay opacity-0 group-hover:opacity-100 transition-opacity duration-500 flex flex-col justify-end p-6">
<h3 class="text-white font-headline font-extrabold text-xl uppercase italic">Premium Recovery</h3>
</div>
</div>
<!-- Image 8: Protein Bar -->
<div class="md:col-span-4 md:row-span-1 group relative overflow-hidden rounded-xl bg-surface-container-low">
<img alt="Protein Bar" class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" data-alt="sleek modern juice bar counter in a gym with blender bottles and a technical black menu board" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBqIEMRzy8ZirYQQ6FDwpFlSMJ3AcOIGh46vTm1tdVOQcxafupxZkxpIGblax3SdLiSRoMNXDLIueQ2RoVJgADVIOF4esQpRVBLH4vcOMLqX7EIiuQfuugneCJJR72oJtD7kekjWvB5BANz31Sgunoc1Jtj-14LBbDLBNz7WzxqVyAFTPcXnJg9mltxa0DWDDLuhn3Jrrug5KS8IXBCLSVcSwMIXyY54KZQkNe85p_HyVOW59hKrLMza5PG4ZdeM82Hgk-qAglFd5Q"/>
<div class="absolute inset-0 image-overlay opacity-0 group-hover:opacity-100 transition-opacity duration-500 flex flex-col justify-end p-6">
<h3 class="text-white font-headline font-bold text-lg uppercase italic">Fuel Station</h3>
</div>
</div>
<!-- Image 9: Reception -->
<div class="md:col-span-5 md:row-span-1 group relative overflow-hidden rounded-xl bg-surface-container-low">
<img alt="Reception" class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" data-alt="luxury gym reception area with a black marble desk illuminated brand logo and technical check-in tablet" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBo9IDR_eS-W72T0uNkpPGuU1Au71n41Zui2fcux8x2udLlvhAcwe5hvM4Ae8Z6-OFKJEGAbT7FUhuojbhV8BH5Hry-y233X7t9YAyZ4uxOUwSU48zrGVud6Kp7N4VtV1UPiBnMJzvMK9tmq8M6m7S2GivKQx4V-J36DF1Ex9Iq0KD0cxLZhYJhU_wzCvZHcoLr9_iOx5cqLFA3gugpwgC7Ippm7vT0Fl809f-htEZsssiCc8mW-Veq0mvAg48r1i50f8Jwzvb5SZQ"/>
<div class="absolute inset-0 image-overlay opacity-0 group-hover:opacity-100 transition-opacity duration-500 flex flex-col justify-end p-6">
<h3 class="text-white font-headline font-bold text-lg uppercase italic">The Arrival</h3>
</div>
</div>
<!-- Image 10: Steam/Sauna -->
<div class="md:col-span-3 md:row-span-1 group relative overflow-hidden rounded-xl bg-surface-container-low">
<img alt="Sauna" class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" data-alt="contemporary dark tiled steam room with soft ethereal atmospheric lighting and misty steam atmosphere" src="https://lh3.googleusercontent.com/aida-public/AB6AXuB6bOexxRyvPETwyQZTplKyExwx1HgRkiG34QuFyrQXsjbuYAIph7laYFjrN_GgkHxXBl_ADxD5ClkppN-Llh5-4xhoFWTtQtSZ1oWFg6WCkK7TTwzeqm_gCNSkAnVhUF1D5IyucrK073qIRpwWE1cEN_Um2Lt2S2xhTvsg5oD4lPPEy5VTzyNmLwlnjhUDl2HdX6wxfFIYZgmKT1EJzK6HZIRx8HAt1J2Gb11bGUdJ4II594duT40GKkXgZusN2blm5Hk4YyxRVN8"/>
<div class="absolute inset-0 image-overlay opacity-0 group-hover:opacity-100 transition-opacity duration-500 flex flex-col justify-end p-6">
<h3 class="text-white font-headline font-bold text-lg uppercase italic">Thermal Reset</h3>
</div>
</div>
</div>
</div>
</section>
</main>
<!-- Footer -->
<footer class="bg-zinc-950 w-full pt-20 pb-10 border-t border-white/5">
<div class="grid grid-cols-2 md:grid-cols-4 gap-12 px-8 max-w-7xl mx-auto">
<div>
<span class="text-xl font-black text-white mb-6 block font-headline tracking-tighter italic">BREAK &amp; BUILD</span>
<p class="text-zinc-500 font-label text-sm leading-relaxed max-w-xs">
                    Engineering superior human performance through elite facilities and data-driven training methodologies.
                </p>
</div>
<div class="flex flex-col gap-4">
<h4 class="text-white font-bold text-sm uppercase tracking-widest mb-2">Facilities</h4>
<a class="text-zinc-500 hover:text-orange-400 transition-colors font-label text-sm" href="#">Training Area</a>
<a class="text-zinc-500 hover:text-orange-400 transition-colors font-label text-sm" href="#">Recovery Lab</a>
<a class="text-zinc-500 hover:text-orange-400 transition-colors font-label text-sm" href="#">Fuel Bar</a>
</div>
<div class="flex flex-col gap-4">
<h4 class="text-white font-bold text-sm uppercase tracking-widest mb-2">Membership</h4>
<a class="text-zinc-500 hover:text-orange-400 transition-colors font-label text-sm" href="#">Elite Plan</a>
<a class="text-zinc-500 hover:text-orange-400 transition-colors font-label text-sm" href="#">Pro Training</a>
<a class="text-zinc-500 hover:text-orange-400 transition-colors font-label text-sm" href="#">Guest Pass</a>
</div>
<div class="flex flex-col gap-4">
<h4 class="text-white font-bold text-sm uppercase tracking-widest mb-2">Contact</h4>
<a class="text-zinc-500 hover:text-orange-400 transition-colors font-label text-sm" href="#">Instagram</a>
<a class="text-zinc-500 hover:text-orange-400 transition-colors font-label text-sm" href="#">YouTube</a>
<a class="text-zinc-500 hover:text-orange-400 transition-colors font-label text-sm" href="#">Locations</a>
</div>
</div>
<div class="max-w-7xl mx-auto px-8 mt-20 pt-10 border-t border-white/5 flex flex-col md:flex-row justify-between items-center gap-6">
<p class="text-zinc-600 font-label text-xs tracking-widest uppercase">© 2024 BREAK &amp; BUILD. ENGINEERED FOR PERFORMANCE.</p>
<div class="flex gap-8">
<a class="text-zinc-600 hover:text-white transition-colors text-xs tracking-widest uppercase" href="#">Privacy Policy</a>
<a class="text-zinc-600 hover:text-white transition-colors text-xs tracking-widest uppercase" href="#">Terms of Service</a>
</div>
</div>
</footer>
</body></html>


15. Brand: Break & Build — a premium modern gym.
Style: Dark mode, cinematic, luxury fitness brand aesthetic.
Fonts: Outfit (headings, bold), Inter (body text).
Color palette: Background #0A0A0F (deep dark), Cards #111118, Cards Hover #1A1A24, Elevated #16161F, Surface #1E1E2A, Text Primary #F5F5F7, Text Secondary #A1A1AA, Text Muted #71717A, Primary Orange #FF6B2C, Secondary Purple #7C3AED, Accent Green #06D6A0, Danger Red #FF4757.
Gradient: Orange-to-purple linear gradient used on hero text, CTA buttons, and featured badges.
Shadows: Deep black drop shadows on cards, orange glow on hover for primary elements.
Border radius: 12px for cards, 24px for pricing cards, full pill for buttons.
Style notes: Glassmorphism navbar with blur backdrop, smooth hover transitions (cards lift 4px), staggered fade-in animations on scroll. The website is a multi-page scrollable site with fixed top navigation.

Design a premium dark-mode gym website EVENTS page for "Break & Build" gym. Multi-section scrollable website page showcasing upcoming and past events, NOT a poster.

TOP NAVIGATION BAR (same fixed glassmorphism navbar):
Brand icon + "Break & Build" | Home, Plans, Classes, Trainers, About, Contact | "Login" gradient pill.

SECTION 1 — PAGE HEADER (dark with orange glow):
Heading: "Events & Challenges" with "Events" in gradient.
Subtitle: "Join our fitness challenges, workshops, and community events. Push your limits together."

SECTION 2 — FEATURED EVENT (full-width card):
Dark card bg, rounded 16px, border, overflow hidden.
Left side: Large gradient background placeholder (orange-purple) with "🏆" emoji and "30-DAY" text overlay.
Right side: "30-Day Transformation Challenge" in bold white Outfit heading.
"April 1 – April 30, 2026" in orange text.
"Push your body and mind to the limit with our signature 30-day challenge. Includes daily workout plans, nutrition guidance, weekly weigh-ins, and a final transformation showcase. Top 3 transformations win free memberships!" in muted gray.
"42 / 50 spots filled" with green progress bar at 84%.
"Register Now →" gradient pill button.
Badge: "🔥 Starting Soon" in orange pill at top.

SECTION 3 — UPCOMING EVENTS GRID (3-column grid):

Card 1:
Image placeholder (dark gradient, 🧘 yoga icon).
"Sunday Yoga Workshop" in bold white.
"Sun, Apr 6 — 7:00 AM to 9:00 AM" in orange.
"A 2-hour immersive yoga session with international instructor Priya Sharma. All levels welcome." in muted gray.
"15 / 20 spots" — green bar.
"Register" outline pill button.

Card 2:
Image placeholder (dark, 🏃 running icon).
"5K Community Run" in bold white.
"Sat, Apr 12 — 6:00 AM" in orange.
"Join our monthly community run through the city. All participants get a Break & Build t-shirt and finisher medal." in muted.
"68 / 100 spots" — green bar.
"Register" outline button.

Card 3:
Image placeholder (dark, 💪 nutrition icon).
"Nutrition Masterclass" in bold white.
"Sun, Apr 20 — 4:00 PM to 6:00 PM" in orange.
"Learn meal prep, macro counting, and supplement stacking from certified nutritionist Dr. Anil Kumar." in muted.
"28 / 30 spots" — orange bar (almost full).
"Register" outline button.

SECTION 4 — PAST EVENTS (lighter background #111118):
Heading: "Past Events" in bold white.
3 smaller cards in a row, slightly faded/grayed out:

Card 1: "Holi Fitness Fiesta" — "Mar 14, 2026" — "85 participants" — "View Recap →" link.
Card 2: "Valentine's Couples Workout" — "Feb 14, 2026" — "24 couples" — "View Recap →" link.
Card 3: "New Year Resolution Kickoff" — "Jan 1, 2026" — "120 participants" — "View Recap →" link.

BOTTOM — FOOTER (same 4-column layout):
Brand, Quick Links, Members, Contact + copyright bar.

Make this a fully scrollable multi-section website page.

<!DOCTYPE html>

<html class="dark" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>Events &amp; Challenges | BREAK &amp; BUILD</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;600;800;900&amp;family=Inter:wght@400;500;600&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<script id="tailwind-config">
        tailwind.config = {
            darkMode: "class",
            theme: {
                extend: {
                    colors: {
                        "surface-container-high": "#2a292f",
                        "on-tertiary-fixed-variant": "#00513b",
                        "surface-container-highest": "#35343a",
                        "on-primary-fixed-variant": "#802900",
                        "surface": "#131318",
                        "error-container": "#93000a",
                        "error": "#ffb4ab",
                        "primary-container": "#ff6b2c",
                        "outline-variant": "#594139",
                        "on-primary-fixed": "#380d00",
                        "on-primary": "#5b1b00",
                        "on-secondary-fixed-variant": "#5a00c6",
                        "primary": "#ffb59a",
                        "tertiary-fixed": "#54fdc4",
                        "inverse-on-surface": "#303036",
                        "on-background": "#e4e1e9",
                        "tertiary-container": "#00ae81",
                        "surface-container-lowest": "#0e0e13",
                        "surface-bright": "#39383e",
                        "secondary-container": "#6001d1",
                        "surface-dim": "#131318",
                        "on-secondary-fixed": "#25005a",
                        "surface-container": "#1f1f25",
                        "on-tertiary-fixed": "#002116",
                        "outline": "#a98a7f",
                        "inverse-primary": "#a83900",
                        "on-error-container": "#ffdad6",
                        "on-secondary-container": "#c9aeff",
                        "primary-fixed-dim": "#ffb59a",
                        "on-error": "#690005",
                        "inverse-surface": "#e4e1e9",
                        "on-tertiary-container": "#003928",
                        "tertiary": "#27e0a9",
                        "surface-variant": "#35343a",
                        "primary-fixed": "#ffdbcf",
                        "background": "#0A0A0F",
                        "secondary": "#d2bbff",
                        "on-surface": "#e4e1e9",
                        "tertiary-fixed-dim": "#27e0a9",
                        "surface-tint": "#ffb59a",
                        "on-tertiary": "#003827",
                        "on-primary-container": "#5c1c00",
                        "surface-container-low": "#111118",
                        "secondary-fixed-dim": "#d2bbff",
                        "secondary-fixed": "#eaddff",
                        "on-secondary": "#3f008e",
                        "on-surface-variant": "#e2bfb3"
                    },
                    fontFamily: {
                        "headline": ["Lexend"],
                        "body": ["Inter"],
                        "label": ["Inter"]
                    },
                    borderRadius: {"DEFAULT": "0.125rem", "lg": "0.25rem", "xl": "0.5rem", "full": "0.75rem"},
                },
            },
        }
    </script>
<style>
        .material-symbols-outlined {
            font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
        }
        .text-gradient-primary {
            background: linear-gradient(to right, #ff6b2c, #6001d1);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .bg-gradient-primary {
            background: linear-gradient(135deg, #ff6b2c, #6001d1);
        }
        .cinematic-glow {
            box-shadow: 0 0 40px -10px rgba(255, 107, 44, 0.2);
        }
    </style>
<style>
    body {
      min-height: max(884px, 100dvh);
    }
  </style>
  </head>
<body class="bg-background text-on-background font-body selection:bg-primary-container selection:text-on-primary-container">
<!-- TOP APP BAR -->
<header class="bg-zinc-950/60 backdrop-blur-xl fixed top-0 w-full z-50">
<div class="flex justify-between items-center w-full px-8 py-4 max-w-screen-2xl mx-auto">
<div class="flex items-center gap-3">
<span class="material-symbols-outlined text-[#ff6b2c]" style="font-variation-settings: 'FILL' 1;">bolt</span>
<span class="text-2xl font-black tracking-tighter text-transparent bg-clip-text bg-gradient-to-r from-[#ff6b2c] to-[#6001d1] font-headline uppercase">BREAK &amp; BUILD</span>
</div>
<nav class="hidden md:flex items-center gap-8">
<a class="text-zinc-400 font-medium hover:text-white transition-colors" href="#">Home</a>
<a class="text-zinc-400 font-medium hover:text-white transition-colors" href="#">Plans</a>
<a class="text-[#ff6b2c] font-bold border-b-2 border-[#ff6b2c] pb-1" href="#">Events</a>
<a class="text-zinc-400 font-medium hover:text-white transition-colors" href="#">Trainers</a>
</nav>
<button class="bg-primary-container text-on-primary-container px-6 py-2 rounded-xl font-bold tracking-tight active:scale-95 transition-all hover:brightness-110">
                LOGIN
            </button>
</div>
</header>
<main class="pt-32 pb-20 px-6 max-w-7xl mx-auto space-y-24">
<!-- SECTION 1: PAGE HEADER -->
<section class="text-center relative">
<div class="absolute -top-24 left-1/2 -translate-x-1/2 w-96 h-96 bg-primary-container/10 blur-[120px] rounded-full -z-10"></div>
<h1 class="text-5xl md:text-7xl font-black font-headline tracking-tighter uppercase mb-6">
<span class="text-on-background">Challenges &amp; </span><span class="text-gradient-primary">Events</span>
</h1>
<p class="text-zinc-400 max-w-2xl mx-auto text-lg leading-relaxed">
                Join our fitness challenges, workshops, and community events. Push your limits together and architect the strongest version of yourself.
            </p>
</section>
<!-- SECTION 2: FEATURED EVENT -->
<section>
<div class="bg-surface-container-low border border-outline-variant/20 rounded-[1.5rem] overflow-hidden flex flex-col lg:flex-row cinematic-glow">
<!-- Left: Media/Graphic -->
<div class="lg:w-1/2 h-80 lg:h-auto relative bg-gradient-primary flex items-center justify-center p-12 overflow-hidden group">
<div class="absolute inset-0 bg-black/20 group-hover:bg-black/10 transition-colors"></div>
<div class="relative z-10 text-center">
<span class="text-8xl mb-4 block animate-bounce">🏆</span>
<h2 class="text-6xl font-black font-headline tracking-tighter text-white drop-shadow-2xl">30-DAY</h2>
</div>
<!-- Decorative mask overlay -->
<div class="absolute inset-0 bg-[url('https://www.transparenttextures.com/patterns/carbon-fibre.png')] opacity-30 mix-blend-overlay"></div>
</div>
<!-- Right: Content -->
<div class="lg:w-1/2 p-10 md:p-14 flex flex-col justify-center">
<div class="inline-flex items-center gap-2 bg-primary-container/10 text-primary-container px-4 py-1.5 rounded-full text-xs font-bold uppercase tracking-widest mb-6 w-fit">
<span class="material-symbols-outlined text-sm" style="font-variation-settings: 'FILL' 1;">local_fire_department</span>
                        Starting Soon
                    </div>
<h2 class="text-4xl md:text-5xl font-black font-headline text-on-background leading-none mb-4">30-Day Transformation Challenge</h2>
<p class="text-primary-container font-semibold mb-6 flex items-center gap-2">
<span class="material-symbols-outlined">calendar_today</span>
                        April 1 – April 30, 2026
                    </p>
<p class="text-zinc-400 text-lg mb-10 leading-relaxed">
                        Push your body and mind to the limit with our signature 30-day challenge. Includes daily workout plans, nutrition guidance, weekly weigh-ins, and a final transformation showcase. Top 3 transformations win free memberships!
                    </p>
<div class="mb-10">
<div class="flex justify-between items-end mb-3">
<span class="text-on-background font-bold text-lg">42 / 50 spots filled</span>
<span class="text-tertiary font-bold">84%</span>
</div>
<div class="w-full h-3 bg-surface-container-highest rounded-full overflow-hidden">
<div class="h-full bg-tertiary-container w-[84%] rounded-full"></div>
</div>
</div>
<button class="bg-gradient-primary text-white font-black font-headline px-10 py-5 rounded-xl uppercase tracking-tighter flex items-center justify-center gap-3 hover:scale-[1.02] transition-transform active:scale-95 text-xl">
                        Register Now
                        <span class="material-symbols-outlined">arrow_forward</span>
</button>
</div>
</div>
</section>
<!-- SECTION 3: UPCOMING EVENTS GRID -->
<section class="space-y-12">
<h3 class="text-3xl font-black font-headline uppercase tracking-tight text-on-background">Upcoming Arena Sessions</h3>
<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
<!-- Card 1: Yoga -->
<div class="bg-surface-container-low rounded-[1.25rem] p-8 border border-outline-variant/10 flex flex-col h-full hover:bg-surface-container-high transition-colors">
<div class="w-14 h-14 rounded-xl bg-secondary-container/20 flex items-center justify-center text-secondary mb-6">
<span class="material-symbols-outlined text-3xl">self_improvement</span>
</div>
<h4 class="text-2xl font-bold font-headline mb-2">Sunday Yoga Workshop</h4>
<p class="text-primary text-sm font-semibold mb-4">Sun, Apr 6 — 7:00 AM to 9:00 AM</p>
<p class="text-zinc-400 mb-8 flex-grow">A 2-hour immersive yoga session with international instructor Priya Sharma. All levels welcome to find their flow.</p>
<div class="space-y-4">
<div class="flex justify-between text-sm font-bold mb-1">
<span class="text-zinc-500">15 / 20 spots</span>
<span class="text-tertiary">75%</span>
</div>
<div class="w-full h-2 bg-surface-container-highest rounded-full">
<div class="h-full bg-tertiary-container w-[75%] rounded-full"></div>
</div>
<button class="w-full border border-outline-variant/30 text-on-background font-bold py-3 rounded-xl hover:bg-white/5 transition-colors mt-4">Register</button>
</div>
</div>
<!-- Card 2: Run -->
<div class="bg-surface-container-low rounded-[1.25rem] p-8 border border-outline-variant/10 flex flex-col h-full hover:bg-surface-container-high transition-colors">
<div class="w-14 h-14 rounded-xl bg-primary-container/20 flex items-center justify-center text-primary-container mb-6">
<span class="material-symbols-outlined text-3xl">directions_run</span>
</div>
<h4 class="text-2xl font-bold font-headline mb-2">5K Community Run</h4>
<p class="text-primary text-sm font-semibold mb-4">Sat, Apr 12 — 6:00 AM</p>
<p class="text-zinc-400 mb-8 flex-grow">Join our monthly community run through the city. All participants get a Break &amp; Build t-shirt and finisher medal.</p>
<div class="space-y-4">
<div class="flex justify-between text-sm font-bold mb-1">
<span class="text-zinc-500">68 / 100 spots</span>
<span class="text-tertiary">68%</span>
</div>
<div class="w-full h-2 bg-surface-container-highest rounded-full">
<div class="h-full bg-tertiary-container w-[68%] rounded-full"></div>
</div>
<button class="w-full border border-outline-variant/30 text-on-background font-bold py-3 rounded-xl hover:bg-white/5 transition-colors mt-4">Register</button>
</div>
</div>
<!-- Card 3: Nutrition -->
<div class="bg-surface-container-low rounded-[1.25rem] p-8 border border-outline-variant/10 flex flex-col h-full hover:bg-surface-container-high transition-colors">
<div class="w-14 h-14 rounded-xl bg-tertiary-container/20 flex items-center justify-center text-tertiary mb-6">
<span class="material-symbols-outlined text-3xl">nutrition</span>
</div>
<h4 class="text-2xl font-bold font-headline mb-2">Nutrition Masterclass</h4>
<p class="text-primary text-sm font-semibold mb-4">Sun, Apr 20 — 4:00 PM to 6:00 PM</p>
<p class="text-zinc-400 mb-8 flex-grow">Learn meal prep, macro counting, and supplement stacking from certified nutritionist Dr. Anil Kumar.</p>
<div class="space-y-4">
<div class="flex justify-between text-sm font-bold mb-1">
<span class="text-zinc-500">28 / 30 spots</span>
<span class="text-primary-container">93%</span>
</div>
<div class="w-full h-2 bg-surface-container-highest rounded-full">
<div class="h-full bg-primary-container w-[93%] rounded-full"></div>
</div>
<button class="w-full border border-outline-variant/30 text-on-background font-bold py-3 rounded-xl hover:bg-white/5 transition-colors mt-4">Register</button>
</div>
</div>
</div>
</section>
<!-- SECTION 4: PAST EVENTS -->
<section class="space-y-12">
<div class="flex items-center justify-between">
<h3 class="text-3xl font-black font-headline uppercase tracking-tight text-on-background">The Vault (Past Events)</h3>
<div class="h-[1px] flex-grow mx-8 bg-zinc-800"></div>
</div>
<div class="grid grid-cols-1 md:grid-cols-3 gap-6">
<!-- Past Card 1 -->
<div class="bg-surface-container-low/50 border border-zinc-800/50 p-6 rounded-xl group transition-all">
<h5 class="text-zinc-400 font-bold font-headline text-lg mb-1 group-hover:text-white transition-colors">Holi Fitness Fiesta</h5>
<p class="text-zinc-600 text-sm mb-4">Mar 14, 2026 • 85 participants</p>
<a class="text-primary-container text-xs font-black uppercase tracking-widest flex items-center gap-2 hover:gap-3 transition-all" href="#">
                        View Recap <span class="material-symbols-outlined text-sm">arrow_forward</span>
</a>
</div>
<!-- Past Card 2 -->
<div class="bg-surface-container-low/50 border border-zinc-800/50 p-6 rounded-xl group transition-all">
<h5 class="text-zinc-400 font-bold font-headline text-lg mb-1 group-hover:text-white transition-colors">Valentine's Couples Workout</h5>
<p class="text-zinc-600 text-sm mb-4">Feb 14, 2026 • 24 couples</p>
<a class="text-primary-container text-xs font-black uppercase tracking-widest flex items-center gap-2 hover:gap-3 transition-all" href="#">
                        View Recap <span class="material-symbols-outlined text-sm">arrow_forward</span>
</a>
</div>
<!-- Past Card 3 -->
<div class="bg-surface-container-low/50 border border-zinc-800/50 p-6 rounded-xl group transition-all">
<h5 class="text-zinc-400 font-bold font-headline text-lg mb-1 group-hover:text-white transition-colors">New Year Resolution Kickoff</h5>
<p class="text-zinc-600 text-sm mb-4">Jan 1, 2026 • 120 participants</p>
<a class="text-primary-container text-xs font-black uppercase tracking-widest flex items-center gap-2 hover:gap-3 transition-all" href="#">
                        View Recap <span class="material-symbols-outlined text-sm">arrow_forward</span>
</a>
</div>
</div>
</section>
</main>
<!-- FOOTER -->
<footer class="bg-zinc-950 w-full py-20 border-t border-zinc-800/50">
<div class="grid grid-cols-1 md:grid-cols-4 gap-12 max-w-7xl mx-auto px-8">
<div class="col-span-1 md:col-span-1">
<span class="text-3xl font-black text-[#ff6b2c] uppercase font-headline">BREAK &amp; BUILD</span>
<p class="mt-4 text-zinc-500 font-medium">© 2024 BREAK &amp; BUILD.<br/>CINEMATIC PERFORMANCE LAYER.</p>
</div>
<div>
<h6 class="text-[#ff6b2c] font-black uppercase tracking-widest text-sm mb-6">Navigation</h6>
<ul class="space-y-3">
<li><a class="text-zinc-500 hover:text-white transition-transform hover:translate-x-1 inline-block" href="#">Home</a></li>
<li><a class="text-zinc-500 hover:text-white transition-transform hover:translate-x-1 inline-block" href="#">Plans</a></li>
<li><a class="text-zinc-500 hover:text-white transition-transform hover:translate-x-1 inline-block" href="#">Classes</a></li>
<li><a class="text-zinc-500 hover:text-white transition-transform hover:translate-x-1 inline-block" href="#">Trainers</a></li>
</ul>
</div>
<div>
<h6 class="text-[#ff6b2c] font-black uppercase tracking-widest text-sm mb-6">Support</h6>
<ul class="space-y-3">
<li><a class="text-zinc-500 hover:text-white transition-transform hover:translate-x-1 inline-block" href="#">Membership</a></li>
<li><a class="text-zinc-500 hover:text-white transition-transform hover:translate-x-1 inline-block" href="#">FAQs</a></li>
<li><a class="text-zinc-500 hover:text-white transition-transform hover:translate-x-1 inline-block" href="#">Careers</a></li>
<li><a class="text-zinc-500 hover:text-white transition-transform hover:translate-x-1 inline-block" href="#">Contact</a></li>
</ul>
</div>
<div>
<h6 class="text-[#ff6b2c] font-black uppercase tracking-widest text-sm mb-6">Legal</h6>
<ul class="space-y-3">
<li><a class="text-zinc-500 hover:text-white transition-transform hover:translate-x-1 inline-block" href="#">Privacy Policy</a></li>
<li><a class="text-zinc-500 hover:text-white transition-transform hover:translate-x-1 inline-block" href="#">Terms of Service</a></li>
<li><a class="text-zinc-500 hover:text-white transition-transform hover:translate-x-1 inline-block" href="#">Legal</a></li>
</ul>
</div>
</div>
</footer>
</body></html>

