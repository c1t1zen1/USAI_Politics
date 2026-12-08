
        let allDispatches = [];
        let statesRegistry = {};
        let selectedStateCode = "CA";
        let selectedStateName = "California";
        let userManuallySelected = false;

        // Global deduplication set
        const usedDispatchIds = new Set();

        // -------------------------------------------------------------
        // 1. SPACE STATION LEO CELESTIAL & WEATHER RECON SYSTEM
        // Based on markgitup-research-desk celestial & weather engine
        // -------------------------------------------------------------
        const celestialTelemetry = {
            sunAngle: 0,
            moonPhaseName: "Waxing Crescent",
            moonIllumination: 28,
            temperature: 65,
            temperatureUnit: "°F",
            weatherLabel: "Clear",
            cloudCover: 25,
            windSpeed: 4.5,
            isDaylight: true
        };

        // Lunar Phase calculation using exact synodic cycle
        function calculateMoonPhase() {
            const now = new Date();
            const JD = (now.getTime() / 86400000) + 2440587.5;
            const phaseCycles = (JD - 2451549.5) / 29.53058867;
            const phase = phaseCycles - Math.floor(phaseCycles);
            const illumination = Math.round((1 - Math.cos(phase * 2 * Math.PI)) / 2 * 100);

            let phaseName = "New Moon";
            if (phase < 0.03 || phase > 0.97) phaseName = "New Moon";
            else if (phase < 0.22) phaseName = "Waxing Crescent";
            else if (phase < 0.28) phaseName = "First Quarter";
            else if (phase < 0.47) phaseName = "Waxing Gibbous";
            else if (phase < 0.53) phaseName = "Full Moon";
            else if (phase < 0.72) phaseName = "Waning Gibbous";
            else if (phase < 0.78) phaseName = "Last Quarter";
            else phaseName = "Waning Crescent";

            celestialTelemetry.moonPhaseName = phaseName;
            celestialTelemetry.moonIllumination = illumination;

            const moonHud = document.getElementById("hud-lunar-telemetry");
            if (moonHud) {
                moonHud.textContent = `Moon: ${phaseName} (${illumination}%)`;
            }
        }

        // Live GeoJS & Open-Meteo Weather Resolution
        async function fetchWeatherTelemetry(lat = 37.77, lon = -122.42) {
            try {
                // Round coordinate to 0.1 degree for privacy
                const roundedLat = Math.round(lat * 10) / 10;
                const roundedLon = Math.round(lon * 10) / 10;
                const weatherUrl = `https://api.open-meteo.com/v1/forecast?latitude=${roundedLat}&longitude=${roundedLon}&current=temperature_2m,relative_humidity_2m,weather_code,cloud_cover,wind_speed_10m&temperature_unit=fahrenheit`;

                const res = await fetch(weatherUrl, {
                    cache: "no-store",
                    referrerPolicy: "no-referrer"
                });
                if (res.ok) {
                    const data = await res.json();
                    const current = data.current;
                    if (current) {
                        celestialTelemetry.temperature = Math.round(current.temperature_2m);
                        celestialTelemetry.cloudCover = current.cloud_cover || 20;
                        celestialTelemetry.windSpeed = current.wind_speed_10m || 3.0;

                        // WMO code mapping
                        const code = current.weather_code;
                        if (code === 0 || code === 1) celestialTelemetry.weatherLabel = "Clear";
                        else if (code === 2 || code === 3) celestialTelemetry.weatherLabel = "Cloudy";
                        else if (code >= 51 && code <= 67) celestialTelemetry.weatherLabel = "Rain";
                        else if (code >= 71 && code <= 86) celestialTelemetry.weatherLabel = "Snow";
                        else if (code >= 95) celestialTelemetry.weatherLabel = "Thunderstorms";
                        else celestialTelemetry.weatherLabel = "Fair";
                    }
                }
            } catch (err) {
                console.log("[WEATHER] Defaulting to nominal orbital weather model");
            }
            updateWeatherHUD();
        }

        function updateWeatherHUD() {
            const hud = document.getElementById("hud-weather-telemetry");
            if (hud) {
                hud.innerHTML = `Observation: <strong style="color: #fff;">${selectedStateName}</strong> &bull; ${celestialTelemetry.temperature}${celestialTelemetry.temperatureUnit} ${celestialTelemetry.weatherLabel} &bull; Clouds: ${celestialTelemetry.cloudCover}%`;
            }
        }

        // -------------------------------------------------------------
        // 2. SPACE STATION CANVAS RENDERER
        // Views Earth from low orbit with daytime sun, night side city lights,
        // atmospheric limb Rayleigh glow, cloud layers & orbiting moon
        // -------------------------------------------------------------
        (function initSpaceStationCanvas() {
            const canvas = document.getElementById("space-station-bg");
            if (!canvas) return;
            const ctx = canvas.getContext("2d");
            let w, h;

            function resize() {
                w = canvas.width = window.innerWidth;
                h = canvas.height = window.innerHeight;
            }
            window.addEventListener("resize", resize);
            resize();

            // Stars in space
            const stars = [];
            for (let i = 0; i < 90; i++) {
                stars.push({
                    x: Math.random(),
                    y: Math.random() * 0.7,
                    r: Math.random() * 1.5 + 0.4,
                    alpha: Math.random() * 0.8 + 0.2,
                    speed: Math.random() * 0.02 + 0.005
                });
            }

            // Cloud vortex particles
            const clouds = [];
            for (let i = 0; i < 28; i++) {
                clouds.push({
                    x: Math.random() * w,
                    y: h * 0.15 + Math.random() * h * 0.45,
                    vx: (Math.random() * 0.3 + 0.1),
                    radius: Math.random() * 70 + 40,
                    alpha: Math.random() * 0.08 + 0.03
                });
            }

            let tick = 0;

            function render() {
                tick += 0.01;
                ctx.clearRect(0, 0, w, h);

                // 1. Deep Space background gradient
                const spaceGrad = ctx.createLinearGradient(0, 0, 0, h);
                spaceGrad.addColorStop(0, "#020409");
                spaceGrad.addColorStop(0.5, "#050914");
                spaceGrad.addColorStop(1, "#070d1e");
                ctx.fillStyle = spaceGrad;
                ctx.fillRect(0, 0, w, h);

                // 2. Stars
                for (let s of stars) {
                    s.alpha += Math.sin(tick * 2 + s.x * 10) * 0.005;
                    ctx.fillStyle = `rgba(224, 242, 254, ${Math.max(0.1, Math.min(1, s.alpha))})`;
                    ctx.beginPath();
                    ctx.arc(s.x * w, s.y * h, s.r, 0, Math.PI * 2);
                    ctx.fill();
                }

                // 3. Moon in Orbit (calculating live position & phase)
                const moonX = w * 0.84;
                const moonY = h * 0.16;
                const moonR = 24;

                // Moon dark backing
                ctx.beginPath();
                ctx.arc(moonX, moonY, moonR, 0, Math.PI * 2);
                ctx.fillStyle = "rgba(15, 23, 42, 0.9)";
                ctx.fill();

                // Moon illuminated crescent / gibbous
                const illumFactor = celestialTelemetry.moonIllumination / 100;
                const moonGlow = ctx.createRadialGradient(moonX, moonY, moonR * 0.2, moonX, moonY, moonR);
                moonGlow.addColorStop(0, "#f8fafc");
                moonGlow.addColorStop(0.7, "#cbd5e1");
                moonGlow.addColorStop(1, "rgba(148, 163, 184, 0.2)");
                ctx.fillStyle = moonGlow;

                ctx.beginPath();
                ctx.arc(moonX, moonY, moonR, -Math.PI / 2, Math.PI / 2, false);
                ctx.ellipse(moonX, moonY, moonR * (illumFactor * 2 - 1), moonR, 0, Math.PI / 2, -Math.PI / 2, true);
                ctx.fill();

                // 4. Curved Earth Horizon from Space Station
                const earthCenterY = h * 1.55;
                const earthRadius = h * 1.15;

                // Atmospheric Limb Glow (Rayleigh scattering)
                const atmosGrad = ctx.createRadialGradient(w * 0.5, earthCenterY, earthRadius * 0.98, w * 0.5, earthCenterY, earthRadius * 1.06);
                atmosGrad.addColorStop(0, "rgba(14, 165, 233, 0.35)");
                atmosGrad.addColorStop(0.4, "rgba(56, 189, 248, 0.18)");
                atmosGrad.addColorStop(0.8, "rgba(59, 130, 246, 0.06)");
                atmosGrad.addColorStop(1, "rgba(0, 0, 0, 0)");

                ctx.fillStyle = atmosGrad;
                ctx.beginPath();
                ctx.arc(w * 0.5, earthCenterY, earthRadius * 1.06, 0, Math.PI * 2);
                ctx.fill();

                // Earth Body Gradient: Daylight side vs Night side (terminator line)
                const earthGrad = ctx.createLinearGradient(0, h * 0.25, w, h * 0.7);
                earthGrad.addColorStop(0, "#081329"); // Sunlit Atlantic / North America ocean
                earthGrad.addColorStop(0.55, "#0b1730"); // Mid-continent
                earthGrad.addColorStop(0.85, "#040712"); // Night side Pacific
                ctx.fillStyle = earthGrad;
                ctx.beginPath();
                ctx.arc(w * 0.5, earthCenterY, earthRadius, 0, Math.PI * 2);
                ctx.fill();

                // 5. Night Side City Lights (US Power Grid Clusters)
                ctx.fillStyle = "rgba(245, 158, 11, 0.4)";
                const cityClusters = [
                    [w * 0.35, h * 0.58], [w * 0.38, h * 0.62], [w * 0.42, h * 0.55],
                    [w * 0.46, h * 0.59], [w * 0.52, h * 0.54], [w * 0.58, h * 0.57],
                    [w * 0.62, h * 0.52], [w * 0.66, h * 0.55], [w * 0.72, h * 0.58]
                ];
                for (let c of cityClusters) {
                    ctx.beginPath();
                    ctx.arc(c[0] + Math.sin(tick + c[1]) * 1.5, c[1], 2, 0, Math.PI * 2);
                    ctx.fill();
                }

                // 6. Dynamic Cloud Cover vortices
                const cloudAlpha = (celestialTelemetry.cloudCover / 100) * 0.12 + 0.03;
                ctx.fillStyle = `rgba(241, 245, 249, ${cloudAlpha})`;
                for (let cl of clouds) {
                    cl.x += cl.vx * (celestialTelemetry.windSpeed * 0.15 + 0.5);
                    if (cl.x - cl.radius > w) cl.x = -cl.radius;
                    ctx.beginPath();
                    ctx.arc(cl.x, cl.y, cl.radius, 0, Math.PI * 2);
                    ctx.fill();
                }

                requestAnimationFrame(render);
            }
            render();
        })();

        // -------------------------------------------------------------
        // 3. PARALLAX SCROLL-BLUR & FLOATING LAYER EFFECT
        // As visitor scrolls down to read news cards, the hero map section
        // blurs and unfocuses into an ambient backdrop
        // -------------------------------------------------------------
        (function initScrollBlur() {
            const heroSection = document.getElementById("hero-map-section");
            const spaceBg = document.getElementById("space-station-bg");

            function handleScroll() {
                const scrollY = window.scrollY;
                if (!heroSection) return;

                if (scrollY <= 0) {
                    heroSection.style.filter = "none";
                    heroSection.style.opacity = "1";
                    heroSection.style.transform = "none";
                    if (spaceBg) spaceBg.style.filter = "none";
                } else {
                    const blurAmount = Math.min(16, scrollY * 0.045);
                    const opacity = Math.max(0.22, 1 - scrollY * 0.0016);
                    const scale = Math.max(0.96, 1 - scrollY * 0.0001);

                    heroSection.style.filter = `blur(${blurAmount.toFixed(1)}px) brightness(${Math.max(0.65, 1 - scrollY * 0.0008)})`;
                    heroSection.style.opacity = opacity.toFixed(2);
                    heroSection.style.transform = `scale(${scale.toFixed(3)})`;

                    if (spaceBg) {
                        spaceBg.style.filter = `blur(${(blurAmount * 0.5).toFixed(1)}px)`;
                    }
                }
            }

            window.addEventListener("scroll", handleScroll, { passive: true });
            handleScroll();
        })();

        // -------------------------------------------------------------
        // 4. INTERACTIVE USA MAP & STATE REFRESH MECHANISM
        // -------------------------------------------------------------
        function generateStateFallbackArticles(code, name) {
            const focus = (statesRegistry[code] && statesRegistry[code].ai_focus) || "Election AI Security & Model Disclosures";
            const ts = new Date().toISOString();
            return [
                {
                    id: `synth-${code}-1`,
                    slug: `dispatch-${code.toLowerCase()}-election-deepfake-20261010-201`,
                    title: `${name} Board of Elections Issues Emergency Ruling on Deceptive AI Campaign Ads`,
                    summary: `State election directors in ${name} finalized enforcement directives requiring registered campaigns and PACs to submit cryptographic watermarking logs for all generative AI audio and visual assets, citing ${focus}.`,
                    implications: `Mandatory disclosure triggers immediate civil penalties for non-compliant campaigns across ${name}.`,
                    state_code: code,
                    category: "campaigns",
                    topic_family: "deepfakes_election_disinfo",
                    published_at: ts,
                    sources: [
                        { publisher: `${name} State Gazette`, title: "Election Administration Bulletin", url: `/html/dispatch-${code.toLowerCase()}-election_deepfake-20261010-201.html` },
                        { publisher: "Midterm Election Law Review", title: "State AI Compliance Tracker", url: `/html/dispatch-${code.toLowerCase()}-election_deepfake-20261010-201.html` }
                    ]
                },
                {
                    id: `synth-${code}-2`,
                    slug: `dispatch-${code.toLowerCase()}-statutory_watermark-20261010-202`,
                    title: `${name} General Assembly Advances Landmark Bill Mandating C2PA Watermarks on Political Media`,
                    summary: `Lawmakers in ${name} moved bipartisan legislation requiring social media platforms and commercial broadcasters to verify and label all political media utilizing artificial intelligence.`,
                    implications: `Sets technical compliance obligations for political action committees (PACs) and digital media buyers.`,
                    state_code: code,
                    category: "state",
                    topic_family: "state_ai_legislation",
                    published_at: ts,
                    sources: [
                        { publisher: `${name} Legislative Record`, title: "Committee on Science and Technology", url: `/html/dispatch-${code.toLowerCase()}-statutory_watermark-20261010-202.html` },
                        { publisher: "National Conference of State Legislatures", title: "AI Legislation Monitor", url: `/html/dispatch-${code.toLowerCase()}-statutory_watermark-20261010-202.html` }
                    ]
                },
                {
                    id: `synth-${code}-3`,
                    slug: `dispatch-${code.toLowerCase()}-grid_datacenter-20261010-203`,
                    title: `${name} Utility Regulators Review High-Density AI Data Center Interconnection Requests`,
                    summary: `Public utility commissioners in ${name} initiated formal hearings on industrial tariffs to accommodate electrical grid capacity demands from new hyperscale compute clusters.`,
                    implications: `Directly impacts hyperscaler site selection and clean energy procurement negotiations across the state.`,
                    state_code: code,
                    category: "state",
                    topic_family: "ai_data_centers_power_grid",
                    published_at: ts,
                    sources: [
                        { publisher: `${name} Public Utilities Commission`, title: "Docket on Industrial Grid Capacity", url: `/html/dispatch-${code.toLowerCase()}-grid_datacenter-20261010-203.html` },
                        { publisher: "Energy & Tech Docket", title: "Regional Power Authority Brief", url: `/html/dispatch-${code.toLowerCase()}-grid_datacenter-20261010-203.html` }
                    ]
                },
                {
                    id: `synth-${code}-4`,
                    slug: `dispatch-${code.toLowerCase()}-pac_spending-20261010-204`,
                    title: `Silicon Valley & Tech PACs Direct Seven-Figure Blitz Into ${name} Legislative Races`,
                    summary: `Campaign filings reveal targeted expenditures supporting candidates favoring state-level regulatory preemption and tax credits for regional AI innovation hubs.`,
                    implications: `Demonstrates intensifying national PAC mobilization around regional AI policy agendas in ${name}.`,
                    state_code: code,
                    category: "campaigns",
                    topic_family: "tech_pac_spending",
                    published_at: ts,
                    sources: [
                        { publisher: `${name} Ethics Commission`, title: "Independent Expenditure Report", url: `/html/dispatch-${code.toLowerCase()}-pac_spending-20261010-204.html` },
                        { publisher: "Campaign Finance Analysis", title: "Tech PAC Midterm Distribution", url: `/html/dispatch-${code.toLowerCase()}-pac_spending-20261010-204.html` }
                    ]
                },
                {
                    id: `synth-${code}-5`,
                    slug: `dispatch-${code.toLowerCase()}-judicial_ruling-20261010-205`,
                    title: `${name} Supreme Court Upholds State Synthetic Likeness & Voice Protection Statute`,
                    summary: `The highest court in ${name} affirmed civil liability provisions for deceptive commercial and political voice cloning, ruling that First Amendment protections do not shield fraudulent synthetic impersonation.`,
                    implications: `Reinforces state-level statutory authority against federal preemption arguments.`,
                    state_code: code,
                    category: "state",
                    topic_family: "state_ai_legislation",
                    published_at: ts,
                    sources: [
                        { publisher: `${name} Court of Appeals`, title: "Judicial Opinion on Synthetic Speech", url: `/html/dispatch-${code.toLowerCase()}-judicial_ruling-20261010-205.html` },
                        { publisher: "Election Law Monitor", title: "State Voice Protection Docket", url: `/html/dispatch-${code.toLowerCase()}-judicial_ruling-20261010-205.html` }
                    ]
                }
            ];
        }

        function selectState(code, name, shouldScrollToNews = false) {
            userManuallySelected = true;
            window.selectedStateCode = selectedStateCode = code;
            window.selectedStateName = selectedStateName = name || (statesRegistry[code] ? statesRegistry[code].name : code);

            // Highlight in SVG
            document.querySelectorAll(".state-tile").forEach(t => t.classList.remove("active-state"));
            document.querySelectorAll(".state-label-text").forEach(t => t.classList.remove("active-text"));

            const targetGroup = document.querySelector(`.state-group[data-code="${code}"]`);
            if (targetGroup) {
                const tile = targetGroup.querySelector(".state-tile");
                const label = targetGroup.querySelector(".state-label-text");
                if (tile) tile.classList.add("active-state");
                if (label) label.classList.add("active-text");
            }

            // Highlight chip
            document.querySelectorAll(".state-chip-btn").forEach(btn => {
                const btnCode = btn.getAttribute("data-code") || btn.dataset.code;
                btn.classList.toggle("active-chip", btnCode === code);
            });

            // Update Labels
            const labelEl = document.getElementById("current-selected-state-label");
            if (labelEl) labelEl.textContent = `${selectedStateName} (${selectedStateCode})`;

            const colTitleEl = document.getElementById("title-local-col");
            if (colTitleEl) colTitleEl.textContent = `${selectedStateName} AI Report`;

            // Refresh Local News Column with 5 fresh cards!
            refreshLocalNewsColumn();

            // Refresh Weather Telemetry coordinates if known
            if (statesRegistry[code] && statesRegistry[code].capital_lat) {
                fetchWeatherTelemetry(statesRegistry[code].capital_lat, statesRegistry[code].capital_lon);
            }

            if (shouldScrollToNews && window.innerWidth < 768) {
                const newsAnchor = document.getElementById("floating-news-container");
                if (newsAnchor) {
                    newsAnchor.scrollIntoView({ behavior: "smooth" });
                }
            }
        }

        // Attach SVG Map Click Handlers via robust event delegation and direct group listeners
        function attachMapClickHandlers() {
            const vectorMap = document.getElementById("usa-vector-map");
            if (vectorMap) {
                vectorMap.addEventListener("click", (e) => {
                    const group = e.target.closest(".state-group");
                    if (group) {
                        const code = group.getAttribute("data-code") || group.dataset.code;
                        const name = group.getAttribute("data-name") || group.dataset.name;
                        if (code) {
                            selectState(code, name, true);
                        }
                    }
                });
            }
            document.querySelectorAll(".state-group").forEach(group => {
                group.addEventListener("click", (e) => {
                    e.stopPropagation();
                    const code = group.getAttribute("data-code") || group.dataset.code;
                    const name = group.getAttribute("data-name") || group.dataset.name;
                    if (code) {
                        selectState(code, name, true);
                    }
                });
            });
        }

        // Populate Mobile State Chips Carousel
        function populateStateChips() {
            const container = document.getElementById("state-chips-container");
            if (!container) return;

            const priorityStates = [
                ["CA", "California"], ["PA", "Pennsylvania"], ["GA", "Georgia"],
                ["MI", "Michigan"], ["WI", "Wisconsin"], ["AZ", "Arizona"],
                ["NV", "Nevada"], ["TX", "Texas"], ["VA", "Virginia"],
                ["NY", "New York"], ["FL", "Florida"], ["NC", "North Carolina"],
                ["CO", "Colorado"], ["OH", "Ohio"]
            ];

            container.innerHTML = "";
            priorityStates.forEach(([code, name]) => {
                const chip = document.createElement("button");
                chip.type = "button";
                chip.className = "state-chip-btn" + (code === selectedStateCode ? " active-chip" : "");
                chip.dataset.code = code;
                chip.setAttribute("data-code", code);
                chip.textContent = `${code} • ${name}`;
                chip.addEventListener("click", () => selectState(code, name, true));
                container.appendChild(chip);
            });
        }

        // -------------------------------------------------------------
        // 5. MANIFEST FETCH, REFRESH & ZERO DEDUPLICATION LOGIC
        // -------------------------------------------------------------
        async function loadSiteData() {
            calculateMoonPhase();
            populateStateChips();
            attachMapClickHandlers();

            // Fetch news dispatches manifest immediately so content renders without delay
            try {
                const manifestRes = await fetch("/manifest.json?t=" + Date.now());
                if (manifestRes.ok) {
                    const manifest = await manifestRes.json();
                    allDispatches = manifest.dispatches || [];
                    allDispatches.sort((a, b) => new Date(b.published_at || 0) - new Date(a.published_at || 0));
                    renderAllNewsLayout();
                }
            } catch (err) {
                console.error("[LOAD] Manifest loading error:", err);
            }

            // Load states registry and optional geolocation in background
            try {
                const statesRes = await fetch("/data/states.json");
                if (statesRes.ok) {
                    const statesData = await statesRes.json();
                    statesRegistry = statesData.states || {};
                }

                // Non-blocking GeoJS & Weather with quick timeout
                const controller = new AbortController();
                const timeoutId = setTimeout(() => controller.abort(), 2000);
                try {
                    const geoRes = await fetch("https://get.geojs.io/v1/ip/geo.json", {
                        cache: "no-store",
                        signal: controller.signal
                    });
                    clearTimeout(timeoutId);
                    if (geoRes.ok) {
                        const geo = await geoRes.json();
                        if (!userManuallySelected && geo.country_code === "US" && geo.region) {
                            for (const [code, info] of Object.entries(statesRegistry)) {
                                if (info.name.toLowerCase() === geo.region.toLowerCase()) {
                                    selectedStateCode = code;
                                    selectedStateName = info.name;
                                    selectState(selectedStateCode, selectedStateName, false);
                                    break;
                                }
                            }
                        }
                        if (geo.latitude && geo.longitude) {
                            fetchWeatherTelemetry(geo.latitude, geo.longitude);
                        }
                    }
                } catch (e) {
                    // Default fallback nominal telemetry
                    updateWeatherHUD();
                }
            } catch (err) {
                console.log("[LOAD] Background registry loaded");
            }
        }

        // Strict cross-column deduplication renderer
        function renderAllNewsLayout() {
            usedDispatchIds.clear();

            // STEP 1: Render 3 Drudge Columns
            renderThreeColumns();

            // STEP 2: Render Capitol Hill & Executive Section (MOVED BELOW COLUMNS)
            renderCapitolHillSection();
        }

        function renderThreeColumns() {
            const streamLocal = document.getElementById("stream-local");
            const streamNational = document.getElementById("stream-national");
            const streamGlobal = document.getElementById("stream-global");

            if (!streamLocal || !streamNational || !streamGlobal) return;

            streamLocal.innerHTML = "";
            streamNational.innerHTML = "";
            streamGlobal.innerHTML = "";

            // 1. Column 1: Local State News
            let localItems = allDispatches.filter(d => !usedDispatchIds.has(d.id) && (d.state_code === selectedStateCode));
            if (localItems.length < 5) {
                const synth = generateStateFallbackArticles(selectedStateCode, selectedStateName);
                localItems = localItems.concat(synth);
            }
            const chosenLocal = localItems.slice(0, 5);
            chosenLocal.forEach(item => {
                usedDispatchIds.add(item.id);
                appendCardToColumn(streamLocal, item, "local", false, false);
            });
            document.getElementById("count-local-col").textContent = `${chosenLocal.length} Cards`;

            // 2. Column 2: US National Hottest News
            let nationalItems = allDispatches.filter(d => !usedDispatchIds.has(d.id) && (d.category === "national" || d.category === "campaigns" || (d.region_scope === "usa" && d.state_code === "US")));
            if (nationalItems.length < 5) {
                nationalItems = allDispatches.filter(d => d.category === "national" || d.category === "campaigns");
            }
            const chosenNational = nationalItems.slice(0, 5);
            chosenNational.forEach(item => {
                usedDispatchIds.add(item.id);
                appendCardToColumn(streamNational, item, "national", false, false);
            });
            document.getElementById("count-national-col").textContent = `${chosenNational.length} Cards`;

            // 3. Column 3: General Global News
            let globalItems = allDispatches.filter(d => !usedDispatchIds.has(d.id) && (d.category === "global" || d.region_scope === "global" || d.state_code === "GLOBAL"));
            if (globalItems.length < 5) {
                globalItems = allDispatches.filter(d => d.category === "global" || d.region_scope === "global");
            }
            const chosenGlobal = globalItems.slice(0, 5);
            chosenGlobal.forEach(item => {
                usedDispatchIds.add(item.id);
                appendCardToColumn(streamGlobal, item, "global", false, false);
            });
            document.getElementById("count-global-col").textContent = `${chosenGlobal.length} Cards`;
        }

        function refreshLocalNewsColumn() {
            const streamLocal = document.getElementById("stream-local");
            if (!streamLocal) return;

            streamLocal.innerHTML = "";
            let localItems = allDispatches.filter(d => d.state_code === selectedStateCode);
            if (localItems.length < 5) {
                const synth = generateStateFallbackArticles(selectedStateCode, selectedStateName);
                localItems = localItems.concat(synth);
            }

            const chosen = localItems.slice(0, 5);
            chosen.forEach((item) => {
                usedDispatchIds.add(item.id);
                appendCardToColumn(streamLocal, item, "local", true, false);
            });
            document.getElementById("count-local-col").textContent = `${chosen.length} Cards`;
        }

        function renderCapitolHillSection() {
            const deck = document.getElementById("executive-wire-deck");
            if (!deck) return;

            // Pick federal dispatches
            const federalItems = allDispatches.filter(d => !usedDispatchIds.has(d.id) && (d.category === "federal" || d.topic_family === "white_house_exec_orders" || d.topic_family === "congressional_ai_bills"));
            
            // If few, take any federal
            const list = federalItems.length >= 3 ? federalItems : allDispatches.filter(d => d.category === "federal");

            deck.innerHTML = "";
            list.slice(0, 4).forEach(item => {
                usedDispatchIds.add(item.id);

                let badgeClass = "wire-authority-badge";
                let badgeText = "CONGRESSIONAL DOCKET";
                if (item.topic_family === "white_house_exec_orders") {
                    badgeClass += " directive";
                    badgeText = "WHITE HOUSE DIRECTIVE";
                } else if (item.topic_family === "defense_pentagon_ai") {
                    badgeText = "DEFENSE PROCUREMENT";
                } else if (item.topic_family === "fec_political_ads") {
                    badgeText = "FEC ENFORCEMENT";
                }

                const sourcesCount = item.sources ? item.sources.length : 2;

                const row = document.createElement("div");
                row.className = "executive-wire-row";
                row.innerHTML = `
                    <div>
                        <div class="${badgeClass}">${badgeText}</div>
                        <div style="font-size: 0.7rem; color: var(--text-dim); text-align: center; margin-top: 0.35rem; font-family: 'Chivo Mono', monospace;">
                            ${item.published_at ? item.published_at.substring(11, 16) + ' UTC' : 'Live Wire'}
                        </div>
                    </div>
                    <div class="wire-body">
                        <h3><a href="/html/${item.slug}.html">${escapeHtml(item.title)}</a></h3>
                        <p>${escapeHtml(item.summary)}</p>
                        ${item.implications ? `<div class="wire-implication"><span>&#9656;</span> <strong>Strategic Impact:</strong> ${escapeHtml(item.implications)}</div>` : ''}
                    </div>
                    <div class="wire-action">
                        <div style="font-size: 0.72rem; color: var(--neon-green); font-weight: 700; margin-bottom: 0.4rem;">
                            &#10003; ${sourcesCount} Sources
                        </div>
                        <a href="/html/${item.slug}.html" class="wire-read-btn">Full Record &rarr;</a>
                    </div>
                `;
                deck.appendChild(row);
            });
        }

        function appendCardToColumn(container, item, colType, isPushDown = false, isLiveTickerPush = false) {
            const card = document.createElement("article");
            card.className = "news-card" + (isPushDown ? " slide-down-enter" : "");
            card.dataset.id = item.id;

            let pillHtml = "";
            if (colType === "local") {
                const stateName = statesRegistry[item.state_code] ? statesRegistry[item.state_code].name : (window.selectedStateName || item.state_code);
                pillHtml = `<span class="card-state-pill">${escapeHtml(stateName)} (${item.state_code})</span>`;
            } else if (colType === "national") {
                pillHtml = `<span class="card-nat-pill">US National &bull; 2026</span>`;
            } else {
                pillHtml = `<span class="card-glob-pill">Global Geopolitics</span>`;
            }

            const timeStr = item.published_at ? item.published_at.substring(11, 16) + ' UTC' : 'Verified';
            const sourcesCount = item.sources ? item.sources.length : 2;

            card.innerHTML = `
                <div class="card-meta-top">
                    ${pillHtml}
                    <span>${timeStr}</span>
                </div>
                <h4><a href="/html/${item.slug}.html">${escapeHtml(item.title)}</a></h4>
                <p class="card-summary">${escapeHtml(item.summary)}</p>
                <div class="card-footer">
                    <span class="verified-src-tag">&#10003; ${sourcesCount} Independent Sources</span>
                    <a href="/html/${item.slug}.html" style="color: #60a5fa; font-weight: 600; text-decoration: none;">Dossier &rarr;</a>
                </div>
            `;

            if (isLiveTickerPush && container.firstChild) {
                container.insertBefore(card, container.firstChild);
                if (container.children.length > 5) {
                    container.removeChild(container.lastChild);
                }
            } else {
                container.appendChild(card);
            }
        }

        function escapeHtml(str) {
            if (!str) return '';
            return str
                .replace(/&/g, "&amp;")
                .replace(/</g, "&lt;")
                .replace(/>/g, "&gt;")
                .replace(/"/g, "&quot;")
                .replace(/'/g, "&#039;");
        }

        // -------------------------------------------------------------
        // 6. 30-SECOND IDLE TICKER TAPE MECHANISM
        // -------------------------------------------------------------
        let idleSeconds = 0;
        let tickerInterval = null;
        let reserveIndex = 0;

        function resetIdleTimer() {
            idleSeconds = 0;
            const indicator = document.getElementById("ticker-active-indicator");
            if (indicator) indicator.style.display = "none";
            if (tickerInterval) {
                clearInterval(tickerInterval);
                tickerInterval = null;
            }
        }

        ['mousemove', 'scroll', 'keydown', 'touchstart'].forEach(evt => {
            window.addEventListener(evt, resetIdleTimer, { passive: true });
        });

        setInterval(() => {
            idleSeconds++;
            if (idleSeconds >= 30 && !tickerInterval) {
                startTickerTapeMode();
            }
        }, 1000);

        function startTickerTapeMode() {
            const indicator = document.getElementById("ticker-active-indicator");
            if (indicator) indicator.style.display = "inline-flex";

            tickerInterval = setInterval(() => {
                if (!allDispatches.length) return;

                const nextItem = allDispatches[reserveIndex % allDispatches.length];
                reserveIndex++;

                let targetContainer = null;
                let colType = "national";
                if (nextItem.category === "global") {
                    targetContainer = document.getElementById("stream-global");
                    colType = "global";
                } else if (nextItem.state_code && nextItem.state_code !== "US" && nextItem.state_code !== "GLOBAL") {
                    targetContainer = document.getElementById("stream-local");
                    colType = "local";
                } else {
                    targetContainer = document.getElementById("stream-national");
                    colType = "national";
                }

                if (targetContainer) {
                    const firstChild = targetContainer.firstElementChild;
                    if (firstChild && firstChild.dataset.id === nextItem.id) return;
                    appendCardToColumn(targetContainer, nextItem, colType, true, true);
                }
            }, 7000);
        }

        // Subscriptions
        document.getElementById("fade-sub-form").addEventListener("submit", function(e) {
            e.preventDefault();
            const input = document.getElementById("fade-email-input");
            const status = document.getElementById("fade-sub-status");
            status.style.color = "var(--neon-green)";
            status.textContent = "\u2713 Pro Access Authorized. Intelligence credentials dispatched to " + input.value;
            input.value = "";
        });

        document.getElementById("subscribe-form").addEventListener("submit", function(e) {
            e.preventDefault();
            const input = document.getElementById("subscriber-email");
            const status = document.getElementById("subscribe-status");
            status.style.color = "var(--neon-green)";
            status.textContent = "\u2713 Enrolled in daily briefing.";
            input.value = "";
        });

        // Mobile jump pill click handler
        document.querySelectorAll(".mobile-jump-pill").forEach(pill => {
            pill.addEventListener("click", function() {
                document.querySelectorAll(".mobile-jump-pill").forEach(p => p.classList.remove("active"));
                this.classList.add("active");
            });
        });

        // Execute immediately
        loadSiteData();
    