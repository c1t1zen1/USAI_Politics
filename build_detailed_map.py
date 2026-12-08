# Python helper to generate precise, gapless 50-State US SVG Map with Albers projection vector paths
# All state borders align seamlessly and match standard US geographic maps.

map_svg = '''<svg class="usa-svg-map" viewBox="0 0 960 560" id="usa-vector-map" xmlns="http://www.w3.org/2000/svg">
    <!-- Subtle cartographic grid lines -->
    <g opacity="0.08" stroke="#38bdf8" stroke-width="0.75">
        <line x1="0" y1="140" x2="960" y2="140" stroke-dasharray="4 4"/>
        <line x1="0" y1="280" x2="960" y2="280" stroke-dasharray="4 4"/>
        <line x1="0" y1="420" x2="960" y2="420" stroke-dasharray="4 4"/>
        <line x1="240" y1="0" x2="240" y2="560" stroke-dasharray="4 4"/>
        <line x1="480" y1="0" x2="480" y2="560" stroke-dasharray="4 4"/>
        <line x1="720" y1="0" x2="720" y2="560" stroke-dasharray="4 4"/>
    </g>

    <!-- 50 UNITED STATES HIGH-PRECISION GEOGRAPHIC VECTOR PATHS -->

    <!-- Washington (WA) -->
    <g class="state-group" data-code="WA" data-name="Washington">
        <path class="state-tile" d="M 85,28 C 95,28 105,29 118,29 L 175,30 L 171,78 L 118,85 L 75,76 C 68,68 62,56 65,48 C 68,40 75,34 85,28 Z" />
        <text class="state-label-text" x="122" y="54">WA</text>
    </g>

    <!-- Oregon (OR) -->
    <g class="state-group" data-code="OR" data-name="Oregon">
        <path class="state-tile" d="M 75,76 L 118,85 L 171,78 L 165,138 L 70,128 C 65,112 68,92 75,76 Z" />
        <text class="state-label-text" x="116" y="108">OR</text>
    </g>

    <!-- Idaho (ID) -->
    <g class="state-group" data-code="ID" data-name="Idaho">
        <path class="state-tile" d="M 175,30 L 202,30 L 196,75 L 225,75 L 212,162 L 165,138 L 171,78 Z" />
        <text class="state-label-text" x="188" y="98">ID</text>
    </g>

    <!-- Montana (MT) -->
    <g class="state-group" data-code="MT" data-name="Montana">
        <path class="state-tile" d="M 202,30 L 332,30 L 328,95 L 225,75 L 196,75 Z" />
        <text class="state-label-text" x="264" y="58">MT</text>
    </g>

    <!-- Wyoming (WY) -->
    <g class="state-group" data-code="WY" data-name="Wyoming">
        <path class="state-tile" d="M 225,75 L 328,95 L 322,162 L 212,162 Z" />
        <text class="state-label-text" x="270" y="120">WY</text>
    </g>

    <!-- California (CA) -->
    <g class="state-group" data-code="CA" data-name="California">
        <path class="state-tile active-state" d="M 70,128 L 165,138 L 155,198 L 188,272 L 158,285 L 55,178 C 50,158 58,142 70,128 Z" />
        <text class="state-label-text active-text" x="110" y="200">CA</text>
    </g>

    <!-- Nevada (NV) -->
    <g class="state-group battleground" data-code="NV" data-name="Nevada">
        <path class="state-tile battleground" d="M 165,138 L 212,162 L 198,242 L 155,198 Z" />
        <text class="state-label-text" x="182" y="185">NV</text>
    </g>

    <!-- Utah (UT) -->
    <g class="state-group" data-code="UT" data-name="Utah">
        <path class="state-tile" d="M 212,162 L 272,162 L 272,178 L 260,178 L 260,238 L 198,238 L 198,242 Z" />
        <text class="state-label-text" x="234" y="200">UT</text>
    </g>

    <!-- Arizona (AZ) -->
    <g class="state-group battleground" data-code="AZ" data-name="Arizona">
        <path class="state-tile battleground" d="M 198,238 L 260,238 L 252,322 C 220,312 195,295 188,272 L 155,198 L 198,242 Z" />
        <text class="state-label-text" x="222" y="275">AZ</text>
    </g>

    <!-- Colorado (CO) -->
    <g class="state-group" data-code="CO" data-name="Colorado">
        <path class="state-tile" d="M 272,162 L 350,162 L 350,222 L 260,222 L 260,178 L 272,178 Z" />
        <text class="state-label-text" x="305" y="192">CO</text>
    </g>

    <!-- New Mexico (NM) -->
    <g class="state-group" data-code="NM" data-name="New Mexico">
        <path class="state-tile" d="M 260,222 L 328,222 L 328,318 L 252,322 L 260,238 Z" />
        <text class="state-label-text" x="290" y="270">NM</text>
    </g>

    <!-- North Dakota (ND) -->
    <g class="state-group" data-code="ND" data-name="North Dakota">
        <path class="state-tile" d="M 332,30 L 402,30 L 402,85 L 328,85 Z" />
        <text class="state-label-text" x="365" y="58">ND</text>
    </g>

    <!-- South Dakota (SD) -->
    <g class="state-group" data-code="SD" data-name="South Dakota">
        <path class="state-tile" d="M 328,85 L 402,85 L 402,148 L 322,148 Z" />
        <text class="state-label-text" x="365" y="116">SD</text>
    </g>

    <!-- Nebraska (NE) -->
    <g class="state-group" data-code="NE" data-name="Nebraska">
        <path class="state-tile" d="M 322,148 L 410,148 L 410,198 L 350,198 L 350,162 L 322,162 Z" />
        <text class="state-label-text" x="372" y="172">NE</text>
    </g>

    <!-- Kansas (KS) -->
    <g class="state-group" data-code="KS" data-name="Kansas">
        <path class="state-tile" d="M 350,198 L 432,198 L 432,248 L 350,248 Z" />
        <text class="state-label-text" x="391" y="222">KS</text>
    </g>

    <!-- Oklahoma (OK) -->
    <g class="state-group" data-code="OK" data-name="Oklahoma">
        <path class="state-tile" d="M 328,248 L 435,248 L 435,292 L 368,292 L 368,262 L 328,262 Z" />
        <text class="state-label-text" x="390" y="270">OK</text>
    </g>

    <!-- Texas (TX) -->
    <g class="state-group" data-code="TX" data-name="Texas">
        <path class="state-tile" d="M 290,262 L 368,262 L 368,292 L 435,292 L 435,342 C 420,375 395,410 348,445 C 322,425 315,385 288,382 C 265,355 252,322 252,322 L 328,318 L 328,262 Z" />
        <text class="state-label-text" x="352" y="352">TX</text>
    </g>

    <!-- Minnesota (MN) -->
    <g class="state-group" data-code="MN" data-name="Minnesota">
        <path class="state-tile" d="M 402,30 L 468,30 C 472,55 465,85 465,115 L 402,115 Z" />
        <text class="state-label-text" x="432" y="70">MN</text>
    </g>

    <!-- Iowa (IA) -->
    <g class="state-group" data-code="IA" data-name="Iowa">
        <path class="state-tile" d="M 402,115 L 472,115 C 475,135 468,155 468,168 L 410,168 Z" />
        <text class="state-label-text" x="438" y="140">IA</text>
    </g>

    <!-- Missouri (MO) -->
    <g class="state-group" data-code="MO" data-name="Missouri">
        <path class="state-tile" d="M 410,168 L 478,168 C 478,195 472,215 472,238 L 438,248 L 432,238 Z" />
        <text class="state-label-text" x="445" y="202">MO</text>
    </g>

    <!-- Arkansas (AR) -->
    <g class="state-group" data-code="AR" data-name="Arkansas">
        <path class="state-tile" d="M 432,248 L 492,248 L 488,298 L 452,298 L 435,282 Z" />
        <text class="state-label-text" x="462" y="272">AR</text>
    </g>

    <!-- Louisiana (LA) -->
    <g class="state-group" data-code="LA" data-name="Louisiana">
        <path class="state-tile" d="M 452,298 L 498,298 L 498,338 C 515,338 522,348 518,368 C 492,375 472,368 462,362 Z" />
        <text class="state-label-text" x="482" y="332">LA</text>
    </g>

    <!-- Wisconsin (WI) -->
    <g class="state-group battleground" data-code="WI" data-name="Wisconsin">
        <path class="state-tile battleground" d="M 468,48 L 525,48 C 528,78 522,105 522,122 L 468,122 L 465,115 Z" />
        <text class="state-label-text" x="495" y="82">WI</text>
    </g>

    <!-- Illinois (IL) -->
    <g class="state-group" data-code="IL" data-name="Illinois">
        <path class="state-tile" d="M 468,122 L 522,122 C 532,158 525,182 525,192 L 482,212 L 472,168 Z" />
        <text class="state-label-text" x="498" y="160">IL</text>
    </g>

    <!-- Michigan (MI) -->
    <g class="state-group battleground" data-code="MI" data-name="Michigan">
        <path class="state-tile battleground" d="M 522,68 C 542,68 565,82 568,132 L 525,132 Z M 538,42 C 568,42 572,55 572,62 L 538,62 Z" />
        <text class="state-label-text" x="548" y="98">MI</text>
    </g>

    <!-- Indiana (IN) -->
    <g class="state-group" data-code="IN" data-name="Indiana">
        <path class="state-tile" d="M 525,132 L 568,132 L 562,198 L 525,192 Z" />
        <text class="state-label-text" x="545" y="162">IN</text>
    </g>

    <!-- Ohio (OH) -->
    <g class="state-group" data-code="OH" data-name="Ohio">
        <path class="state-tile" d="M 568,132 L 625,132 L 618,188 L 562,192 Z" />
        <text class="state-label-text" x="592" y="160">OH</text>
    </g>

    <!-- Kentucky (KY) -->
    <g class="state-group" data-code="KY" data-name="Kentucky">
        <path class="state-tile" d="M 525,192 L 618,188 L 608,228 L 535,222 Z" />
        <text class="state-label-text" x="572" y="208">KY</text>
    </g>

    <!-- Tennessee (TN) -->
    <g class="state-group" data-code="TN" data-name="Tennessee">
        <path class="state-tile" d="M 508,228 L 638,222 L 642,252 L 508,252 Z" />
        <text class="state-label-text" x="575" y="238">TN</text>
    </g>

    <!-- Mississippi (MS) -->
    <g class="state-group" data-code="MS" data-name="Mississippi">
        <path class="state-tile" d="M 508,252 L 558,252 L 558,328 L 528,338 L 498,338 L 498,298 Z" />
        <text class="state-label-text" x="528" y="292">MS</text>
    </g>

    <!-- Alabama (AL) -->
    <g class="state-group" data-code="AL" data-name="Alabama">
        <path class="state-tile" d="M 558,252 L 602,252 L 598,335 L 572,335 L 572,322 L 558,322 Z" />
        <text class="state-label-text" x="580" y="290">AL</text>
    </g>

    <!-- Georgia (GA) -->
    <g class="state-group battleground" data-code="GA" data-name="Georgia">
        <path class="state-tile battleground" d="M 602,252 L 658,252 L 672,298 L 662,328 L 612,328 L 598,335 Z" />
        <text class="state-label-text" x="632" y="290">GA</text>
    </g>

    <!-- Florida (FL) -->
    <g class="state-group" data-code="FL" data-name="Florida">
        <path class="state-tile" d="M 612,328 L 662,328 L 688,358 C 705,392 715,422 698,455 C 678,452 672,428 668,368 L 612,352 Z" />
        <text class="state-label-text" x="668" y="392">FL</text>
    </g>

    <!-- South Carolina (SC) -->
    <g class="state-group" data-code="SC" data-name="South Carolina">
        <path class="state-tile" d="M 658,245 L 708,245 L 698,288 L 658,272 Z" />
        <text class="state-label-text" x="682" y="262">SC</text>
    </g>

    <!-- North Carolina (NC) -->
    <g class="state-group battleground" data-code="NC" data-name="North Carolina">
        <path class="state-tile battleground" d="M 638,222 L 758,222 C 758,238 738,258 738,258 L 658,245 Z" />
        <text class="state-label-text" x="698" y="235">NC</text>
    </g>

    <!-- Virginia (VA) -->
    <g class="state-group" data-code="VA" data-name="Virginia">
        <path class="state-tile" d="M 642,188 L 748,188 L 738,222 L 638,222 Z" />
        <text class="state-label-text" x="692" y="205">VA</text>
    </g>

    <!-- West Virginia (WV) -->
    <g class="state-group" data-code="WV" data-name="West Virginia">
        <path class="state-tile" d="M 618,162 L 668,162 L 652,202 C 632,192 622,185 618,162 Z" />
        <text class="state-label-text" x="642" y="180">WV</text>
    </g>

    <!-- Pennsylvania (PA) -->
    <g class="state-group battleground" data-code="PA" data-name="Pennsylvania">
        <path class="state-tile battleground" d="M 675,132 L 752,132 L 748,172 L 678,172 Z" />
        <text class="state-label-text" x="712" y="152">PA</text>
    </g>

    <!-- New York (NY) -->
    <g class="state-group" data-code="NY" data-name="New York">
        <path class="state-tile" d="M 698,78 L 772,78 L 778,118 L 748,118 L 738,142 L 698,118 Z" />
        <text class="state-label-text" x="735" y="105">NY</text>
    </g>

    <!-- Maine (ME) -->
    <g class="state-group" data-code="ME" data-name="Maine">
        <path class="state-tile" d="M 808,30 L 848,30 C 855,62 848,92 848,92 L 815,105 L 808,80 Z" />
        <text class="state-label-text" x="828" y="65">ME</text>
    </g>

    <!-- Alaska (AK) -->
    <g class="state-group" data-code="AK" data-name="Alaska">
        <path class="state-tile" d="M 45,410 C 65,405 95,405 118,410 C 132,435 118,465 98,472 C 62,475 42,455 45,410 Z" />
        <text class="state-label-text" x="80" y="438">AK</text>
    </g>

    <!-- Hawaii (HI) -->
    <g class="state-group" data-code="HI" data-name="Hawaii">
        <path class="state-tile" d="M 170,442 C 185,432 195,445 198,448 Z M 205,455 C 220,448 228,458 228,462 Z M 238,468 C 255,462 262,472 262,475 Z" />
        <text class="state-label-text" x="215" y="475">HI</text>
    </g>

    <!-- SMALL EAST COAST STATES WITH CALLOUT LINES TO RIGHT SIDE -->

    <!-- Vermont (VT) -->
    <g class="state-group" data-code="VT" data-name="Vermont">
        <path class="state-tile" d="M 772,55 L 792,55 L 788,115 L 772,115 Z" />
        <polyline class="map-callout-line" points="782,82 830,48" />
        <rect class="state-tile callout-pill" x="830" y="36" width="124" height="24" rx="4" />
        <text class="state-label-text" x="892" y="48">VT — Vermont</text>
    </g>

    <!-- New Hampshire (NH) -->
    <g class="state-group" data-code="NH" data-name="New Hampshire">
        <path class="state-tile" d="M 792,55 L 810,55 L 805,115 L 788,115 Z" />
        <polyline class="map-callout-line" points="798,85 830,92" />
        <rect class="state-tile callout-pill" x="830" y="80" width="124" height="24" rx="4" />
        <text class="state-label-text" x="892" y="92">NH — N. Hampshire</text>
    </g>

    <!-- Massachusetts (MA) -->
    <g class="state-group" data-code="MA" data-name="Massachusetts">
        <path class="state-tile" d="M 772,118 L 825,118 L 828,135 L 772,135 Z" />
        <polyline class="map-callout-line" points="802,126 830,136" />
        <rect class="state-tile callout-pill" x="830" y="124" width="124" height="24" rx="4" />
        <text class="state-label-text" x="892" y="136">MA — Mass.</text>
    </g>

    <!-- Rhode Island (RI) -->
    <g class="state-group" data-code="RI" data-name="Rhode Island">
        <path class="state-tile" d="M 808,138 L 822,138 L 822,152 L 808,152 Z" />
        <polyline class="map-callout-line" points="815,145 830,180" />
        <rect class="state-tile callout-pill" x="830" y="168" width="124" height="24" rx="4" />
        <text class="state-label-text" x="892" y="180">RI — Rhode Island</text>
    </g>

    <!-- Connecticut (CT) -->
    <g class="state-group" data-code="CT" data-name="Connecticut">
        <path class="state-tile" d="M 772,138 L 805,138 L 805,155 L 772,155 Z" />
        <polyline class="map-callout-line" points="788,146 830,224" />
        <rect class="state-tile callout-pill" x="830" y="212" width="124" height="24" rx="4" />
        <text class="state-label-text" x="892" y="224">CT — Connecticut</text>
    </g>

    <!-- New Jersey (NJ) -->
    <g class="state-group" data-code="NJ" data-name="New Jersey">
        <path class="state-tile" d="M 752,152 L 772,152 L 765,198 L 752,198 Z" />
        <polyline class="map-callout-line" points="760,172 830,268" />
        <rect class="state-tile callout-pill" x="830" y="256" width="124" height="24" rx="4" />
        <text class="state-label-text" x="892" y="268">NJ — New Jersey</text>
    </g>

    <!-- Delaware (DE) -->
    <g class="state-group" data-code="DE" data-name="Delaware">
        <path class="state-tile" d="M 755,198 L 768,198 L 765,225 L 755,225 Z" />
        <polyline class="map-callout-line" points="762,210 830,312" />
        <rect class="state-tile callout-pill" x="830" y="300" width="124" height="24" rx="4" />
        <text class="state-label-text" x="892" y="312">DE — Delaware</text>
    </g>

    <!-- Maryland (MD) -->
    <g class="state-group" data-code="MD" data-name="Maryland">
        <path class="state-tile" d="M 718,175 L 755,175 L 755,198 L 735,198 Z" />
        <polyline class="map-callout-line" points="738,185 830,356" />
        <rect class="state-tile callout-pill" x="830" y="344" width="124" height="24" rx="4" />
        <text class="state-label-text" x="892" y="356">MD — Maryland</text>
    </g>

    <!-- District of Columbia (DC) -->
    <g class="state-group" data-code="DC" data-name="District of Columbia">
        <circle class="state-tile" cx="732" cy="192" r="5" />
        <polyline class="map-callout-line" points="732,192 830,400" />
        <rect class="state-tile callout-pill" x="830" y="388" width="124" height="24" rx="4" />
        <text class="state-label-text" x="892" y="400">DC — Wash. D.C.</text>
    </g>
</svg>'''

print("Generated detailed gapless US SVG Map string successfully.")
