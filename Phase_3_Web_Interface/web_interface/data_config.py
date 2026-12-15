# Page and chart titles keyed by the existing MySQL table names.
TABLE_DISPLAY_NAMES = {
    "q1_seasonal_crime": "Seasonal Crime by Community Area",
    "q2_arrest_overall": "Arrest Rates by Crime Type",
    "q2_arrest_location": "Arrest Rates: Residence vs. Street",
    "q2_arrest_domestic": "Arrest Rates: Domestic vs. Non-Domestic Incidents",
    "q3_covid_violent_crime": "Violent Crime During COVID-19 Lockdowns",
    "q4_unrest_property_jump": "Property Crime During the May 2020 Civil Unrest",
    "q4_unrest_arrest_rate": "Arrest Rates During the May 2020 Civil Unrest",
    "q5_cannabis_narcotics": "Narcotics Incidents and Arrest Rates, 2018–2024",
    "q5_cannabis_property": "Property Crime and Arrest Rates, 2018–2024",
    "q5_cannabis_violent": "Violent Crime and Arrest Rates, 2018–2024",
    "q6_2016_crime_volume": "Crime Volume Around the 2016 Violence Surge",
    "q6_2016_arrest_rates": "Arrest Rates Around the 2016 Violence Surge",
    "q6_monthly_transition": "Monthly Crime and Arrest Trends",
    "q7_homicides_by_area": "Homicides by Community Area",
    "q7_homicides_by_year": "Homicides by Year",
    "q7_top_10_communities_2001_2013": "Top 10 Community Areas for Homicides, 2001–2013",
    "q7_original_top_10_homicides_2014_2026": "Homicides in the Original Top 10 Community Areas, 2014–2026",
    "q8_locations": "Transit Incidents by Location Description",
    "q8_group_counts": "Incidents by Location Group",
    "q8_top10_overall": "Top 10 Crime Types Across All Location Groups",
    "q8_top10_cta": "Top 10 Crime Types at CTA Locations",
    "q8_top10_commercial": "Top 10 Crime Types at Commercial and Business Locations",
    "q8_top10_railroad": "Top 10 Crime Types at Railroad Properties and Depots",
    "q9_president_totals": "Incident Totals and Annual Averages by Presidential Term",
    "q9_president_top10": "Top 10 Crime Types by Presidential Term",
    "q10_blocks_missing_ward_or_community": "Blocks with Missing Ward or Community Area Data",
    "q10_blocks_with_ward_and_community": "Blocks with Ward and Community Area Data",
    "q10_unknown_terminal_blocks": "Ward and Community Areas for Unknown and Terminal Blocks",
    "q10_blocks_with_xy": "Blocks with X and Y Coordinate Data",
    "q10_block_locations": "Block Addresses and Geographic Locations",
    "q11_missing_attribute_distribution": "Records by Number of Missing Attributes",
    "q12_missing_geo_by_crime": "Missing Geolocation Data by Crime Type",
    "q12_missing_geo_by_description": "Missing Geolocation Data by Crime Description",
}

CATEGORIES = {
    "geographic_seasonal": {
        "title": "Geographic & Seasonal Crime Patterns",
        "icon": "fa-map-marked-alt",
        "description": "Explore how crime differs across Chicago neighborhoods and seasons.",
        "page_intro": "Explore where crime is concentrated across Chicago, how patterns differ between neighborhoods, and how seasonal changes influence violent and property crime.",
        "questions": [
            {
                "id": "q1",
                "number": "Question 1",
                "title": "Geographic Crime Concentration & Seasonal Spikes",
                "label": "Question 1: Geographic Crime Concentration & Seasonal Spikes",
                "summary": "Explore which Chicago community areas experience the highest concentrations of violent and property crime, and compare seasonal patterns between summer and winter.",
                "tags": ["Neighborhoods", "Seasonality", "Crime Types"],
                "headline": "Violent crime spikes 42% in summer and clusters in lower-income South/West neighborhoods, whereas property crime clusters in wealthier commercial corridors and maintains higher overall volume year-round.",
                "tables": ["q1_seasonal_crime"],
                "analysis": [
                    "Violent Crime Hotspots: Concentrated in lower-income South and West Side neighborhoods, led by Austin (Area 25), South Shore (43), West Englewood (67), North Lawndale (29), and Englewood (68), surging an average of 42% in summer over winter (peaking in Austin at 47,225 vs. 33,668).",
                    "Property Crime Hotspots: Clustered in higher-income, high-retail commercial areas, led by Near North Side (8), The Loop (32), West Town (24), Near West Side (28), and Austin (25), rising 35% in summer (39,000 vs. 28,643 in Near North Side).",
                    "Year-Round Volume Comparison: Across the top 5 areas combined, property crime outnumbers violent crime (281,170 vs. 252,551 incidents; 459,833 vs. 438,036 across the top 10), showing that economic theft persists steadily all year even when cold weather suppresses street violence."
                ]
            },
            {
                "id": "q7",
                "number": "Question 7",
                "title": "Homicide Concentration & Chicago's 'Chiraq' Reputation",
                "label": "Question 7: Homicide Concentration & Chicago's 'Chiraq' Reputation",
                "summary": "Examine where homicides are concentrated across Chicago and how the geographic distribution of these incidents contributes to the city's public reputation.",
                "tags": ["Homicides", "Geographic Concentration", "Community Areas"],
                "headline": "Chicago homicides are heavily concentrated, with 70.22% occurring in just 20 community areas. Although annual counts dropped from an 813 peak in 2021 to 441 in 2025, the top 10 hardest-hit areas increased their share from 42.87% to 45.71%.",
                "tables": [
                    "q7_homicides_by_area",
                    "q7_homicides_by_year",
                    "q7_top_10_communities_2001_2013",
                    "q7_original_top_10_homicides_2014_2026",
                ],
                "analysis": [
                    "Extreme Geographic Concentration: Just 20 of Chicago's 77 community areas account for 9,864 of 14,048 homicides with known locations (70.22%), showing that broad citywide labels like 'Chiraq' mask severe neighborhood-level disparities.",
                    "Multi-Year Trajectory: Citywide annual homicides rose from an average of 501.54/year (2001–2013) to 611.75/year (2014–2026), spiking to 790 in 2016 and peaking at 813 in 2021 before falling back to 441 in 2025 (near 2011's 438).",
                    "Persistent Neighborhood Burden: The original top 10 hardest-hit communities from 2001–2013 increased their share of citywide homicides from 42.87% (2,649) to 45.71% (3,597) in 2014–2026, led by Austin (476 to 743), North Lawndale (250 to 363), and Englewood (260 to 332)."
                ]
            }
        ]
    },
    "policing_policy": {
        "title": "Policing, Arrest Rates & Policy Shifts",
        "icon": "fa-balance-scale",
        "description": "Examine arrest rates across offense types and changes in policing over time.",
        "page_intro": "Investigate why certain offenses result in vastly different arrest rates and how major policy changes and public accountability events reshaped policing outcomes.",
        "questions": [
            {
                "id": "q2",
                "number": "Question 2",
                "title": "Clearance Disparities (Proactive vs. Reactive & Domestic)",
                "label": "Question 2: Clearance Disparities (Proactive vs. Reactive & Domestic)",
                "summary": "Compare arrest rates across proactive offenses, reactive property crimes, and domestic incidents to uncover structural clearance gaps.",
                "tags": ["Arrest Rates", "Clearance Gaps", "Domestic Incidents"],
                "headline": "Proactive on-scene offenses achieve 91%–99.6% arrest rates compared to single-digit clearance (5.7%–9.3%) for reactive property crimes, though domestic flags double or triple arrests on low-clearance offenses.",
                "tables": ["q2_arrest_overall", "q2_arrest_location", "q2_arrest_domestic"],
                "analysis": [
                    "Proactive vs. Reactive Divide: Offenses caught in the moment by officers, including Prostitution (99.56%), Narcotics (99.36% across 757,252 reports), Gambling (99.35%), Liquor Law Violations (99.02%), and Interference with a Public Officer (91.61%), yield near-certain arrests.",
                    "Post-Incident Reporting Lag: Offenses reported after the suspect flees, including Burglary (5.66%), Criminal Damage (6.45%), Criminal Sexual Assault (6.73%), Motor Vehicle Theft (7.41%), and Robbery (9.31%), record single-digit arrest rates across hundreds of thousands of cases.",
                    "Location & Domestic Effects: Street burglaries nearly double residential arrest rates (8.17% vs. 4.72%), while domestic flags double or triple clearance on low-arrest crimes (Burglary jumps from 5.54% to 14.71%; Criminal Damage from 5.64% to 12.66%) because victims can identify known suspects."
                ]
            },
            {
                "id": "q5",
                "number": "Question 5",
                "title": "2020 Cannabis Legalization & Resource Reallocation",
                "label": "Question 5: 2020 Cannabis Legalization & Resource Reallocation",
                "summary": "Analyze how the January 2020 legalization of recreational cannabis impacted narcotics arrests and whether clearance rates shifted for violent or property crimes.",
                "tags": ["Cannabis Policy", "Narcotics", "Resource Allocation"],
                "headline": "Recreational cannabis legalization in 2020 cut CPD narcotics incidents in half, but freed patrol hours failed to improve arrest rates for property (3.34% low) or violent crimes.",
                "tables": ["q5_cannabis_narcotics", "q5_cannabis_property", "q5_cannabis_violent"],
                "analysis": [
                    "Immediate Narcotics Drop: Following January 1, 2020 legalization, narcotics incidents fell by more than half in year one (14,995 in 2019 to 7,268 in 2020, and 4,037 by 2022), while arrest rates stayed between 96.36% and 99.96% due to proactive on-scene enforcement.",
                    "No Property Crime Reallocation: Property incidents rebounded to 110,685 by 2023, yet property arrest efficiency dropped from over 8% pre-legalization down to 3.34% in 2022 (5.39% in 2024).",
                    "Violent Clearance Decline: Violent crime arrest rates fell from 22.72% in 2019 to under 18% from 2021 through 2023 (18.66% in 2024), showing that reduced drug enforcement did not translate into higher clearance on major crimes."
                ]
            },
            {
                "id": "q6",
                "number": "Question 6",
                "title": "Dashcam Footage Release & The 2016 Violence Surge",
                "label": "Question 6: Dashcam Footage Release & The 2016 Violence Surge",
                "summary": "Track monthly crime volumes and arrest rate drops following the late-2015 Laquan McDonald dashcam footage release and into the 2016 violence surge.",
                "tags": ["2016 Surge", "Policing Shifts", "Monthly Trends"],
                "headline": "Following the November 2015 Laquan McDonald video release, monthly proactive stops fell immediately and 2016 homicides surged 57.37% (502 to 790) as annual clearance fell to 19.79%.",
                "tables": ["q6_2016_crime_volume", "q6_2016_arrest_rates", "q6_monthly_transition"],
                "analysis": [
                    "Immediate Enforcement Pullback: Between November and December 2015, monthly narcotics stops fell from 1,602 to 1,127, weapons violations dropped from 240 to 170, and the citywide arrest rate slid from 24.56% to 20.52%.",
                    "2016 Homicide Surge: Monthly homicides jumped from 34 in December 2015 to 54 in January 2016 and peaked at 81 in June 2016, driving annual homicides up 57.37% year-over-year (502 in 2015 to 790 in 2016).",
                    "Multi-Factor Context: Annual narcotics enforcement fell from 21,607 to 13,257 incidents and overall clearance dropped from 26.19% to 19.79%, reflecting both reduced discretionary street stops and strained police-community cooperation."
                ]
            }
        ]
    },
    "major_2020_events": {
        "title": "Major 2020 Events: Lockdowns & Civil Unrest",
        "icon": "fa-calendar-alt",
        "description": "Investigate crime patterns before, during, and after major events in 2020.",
        "page_intro": "Examine how unprecedented disruptions in 2020, including stay-at-home orders and the May civil unrest altered where and how crimes occurred across the city.",
        "questions": [
            {
                "id": "q3",
                "number": "Question 3",
                "title": "Pandemic Lockdown Disruptions (Domestic vs. Street Violence)",
                "label": "Question 3: Pandemic Lockdown Disruptions (Domestic vs. Street Violence)",
                "summary": "Evaluate how COVID-19 stay-at-home orders shifted violent incidents between residential domestic settings and public streets.",
                "tags": ["COVID-19 Lockdowns", "Domestic Violence", "Street Crime"],
                "headline": "March 2020 lockdowns cut reported violent calls by 87.6% while pushing domestic share to a 42.54% peak, followed by a post-reopening surge to 158,351 violent incidents (+56% above pre-lockdown levels).",
                "tables": ["q3_covid_violent_crime"],
                "analysis": [
                    "Lockdown Suppression & Underreporting: During March–May 2020 stay-at-home orders, total violent reports dropped 87.6% (101,333 to 12,524), while the indoor share climbed from 36.36% to 41.73% and domestic calls peaked at 42.54%, reflecting victims trapped 24/7 with abusers unable to report safely.",
                    "Reopening Street Rebound: Once restrictions eased in late 2020, total violent reports jumped back to 47,405 as abusers left home and street calls surged to 41.86% of all violence.",
                    "Post-Pandemic Surge: By 2021–2022, violent crime reached 158,351 incidents (over 56% higher than pre-lockdown), fueled by pandemic business closures, economic strain, and increased firearm carrying."
                ]
            },
            {
                "id": "q4",
                "number": "Question 4",
                "title": "May 2020 Civil Unrest (Commercial Corridors vs. Neighborhoods)",
                "label": "Question 4: May 2020 Civil Unrest (Commercial Corridors vs. Neighborhoods)",
                "summary": "Measure spikes in property offenses and changes in arrest clearance rates during the May 2020 civil unrest across commercial corridors and residential areas.",
                "tags": ["May 2020 Unrest", "Property Crime", "Commercial Corridors"],
                "headline": "During the late-May 2020 civil unrest, looting and property damage quadrupled (+310.43%) in downtown commercial corridors while citywide arrest rates dropped from 18.44% to 13.82%.",
                "tables": ["q4_unrest_property_jump", "q4_unrest_arrest_rate"],
                "analysis": [
                    "Commercial vs. Residential Disparities: Looting and property damage in The Loop and Near North Side jumped 310.43% (115 to 472 incidents), compared to 40.31% in South/West residential neighborhoods (841 to 1,180) and 53.78% citywide (1,759 to 2,705).",
                    "Citywide Clearance Collapse: Total crime across Chicago rose from 7,479 to 9,721 incidents during the two-week window, but total arrests stayed flat (1,379 to 1,343), pulling the overall arrest rate down from 18.44% to 13.82%.",
                    "Operational Strain: Pulling patrol officers off routine neighborhood beats for downtown crowd control and infrastructure protection left standard property calls largely unaddressed."
                ]
            }
        ]
    },
    "public_transit": {
        "title": "Public Transportation & Political Era Trends",
        "icon": "fa-subway",
        "description": "Explore crime on public transportation and trends across different political periods.",
        "page_intro": "Investigate safety across Chicago's CTA bus and rail network and evaluate long-term transit crime shifts across different political eras.",
        "questions": [
            {
                "id": "q8",
                "number": "Question 8",
                "title": "Crime Types & Locations Across Public Transportation",
                "label": "Question 8: Crime Types & Locations Across Public Transportation",
                "summary": "Identify which offenses occur most frequently across CTA platforms, trains, and buses compared to citywide street-level patterns.",
                "tags": ["CTA Transit", "Location Types", "Offense Breakdown"],
                "headline": "Across 21 transit location descriptions grouped into three categories, CTA facilities account for the most incidents (134,704), with theft ranking as the #1 reported crime across CTA, commercial, and railroad properties.",
                "tables": [
                    "q8_group_counts",
                    "q8_locations",
                    "q8_top10_overall",
                    "q8_top10_cta",
                    "q8_top10_commercial",
                    "q8_top10_railroad"
                ],
                "analysis": [
                    "Location Group Breakdown: Filtering 21 transit-related location descriptions into three groups shows CTA facilities lead with 134,704 incidents (led by CTA Platforms at 41,702, Trains at 35,566, and Buses at 28,333), followed by Commercial/Business transit offices (71,875) and Other Railroad Property/Depots (6,680).",
                    "Top Transit Offenses Overall: Across all public transportation incidents, Theft ranks #1 (62,298 cases), followed by Deceptive Practice (28,637), Battery (27,397), Criminal Damage (22,388), and Robbery (13,232).",
                    "Consistent Theft Dominance: While secondary crime rankings vary by venue (such as Deceptive Practice ranking 3rd on CTA vs. 7th on railroad property), Theft remains the single most reported offense across every transit group."
                ]
            },
            {
                "id": "q9",
                "number": "Question 9",
                "title": "Public Transportation Crime Across Presidential Terms",
                "label": "Question 9: Public Transportation Crime Across Presidential Terms",
                "summary": "Compare multi-year transit crime trajectories and arrest rates across changing national political administrations from 2001 to present.",
                "tags": ["Transit Trends", "Multi-Year Eras", "Historical Timeline"],
                "headline": "Annual public transit crime dropped 31% from Bush 1 (10,031/yr) to Obama 2 (6,925/yr) before rebounding 8%–11% under Biden and Trump 2. This shift was driven by declining property theft alongside rising battery and assault.",
                "tables": [
                    "q9_president_totals",
                    "q9_president_top10"
                ],
                "analysis": [
                    "Long-Term Decline & Modest Rebound: Annualized transit incidents fell 31% from 10,031/year under Bush 1 (40,124 total) to 6,925/year under Obama 2 (27,699) and stayed flat under Trump 1 (6,995/year), before rebounding 8%–11% under Biden (7,511/year) and partial Trump 2 (7,667/year).",
                    "Shift from Property to Violent Offenses: Property offenses drove the multi-decade drop, with transit Theft falling from 12,220 (Bush 1) to 6,228 (Biden) and Deceptive Practice falling from 6,255 to 3,269, while Battery peaked at 5,475 and Assault at 2,994 under Biden.",
                    "Contextual Caveat: Because local policing, transit staffing, pandemic ridership drops, and reporting practices operate independently of federal administrations, these figures reflect descriptive era trends rather than presidential policy causation."
                ]
            }
        ]
    },
    "missing_data": {
        "title": "Dataset Integrity & Missing Geolocation Patterns",
        "icon": "fa-search-location",
        "description": "Examine missing records, incomplete location data, and potential limitations in the dataset.",
        "page_intro": "Audit data completeness across all 8.66 million records to uncover systematic gaps in administrative boundaries and geographic coordinates.",
        "questions": [
            {
                "id": "q10",
                "number": "Question 10",
                "title": "Overall Trends in Missing Administrative & Block Data",
                "label": "Question 10: Overall Trends in Missing Administrative & Block Data",
                "summary": "Track how missing ward, community area, and block-level fields are distributed across records and historical reporting years.",
                "tags": ["Data Completeness", "Administrative Fields", "Audit"],
                "headline": "Over 85.0% of all incomplete incident reports have missing Ward or Community Area information, despite having partially-redacted Block data. "
                    "Additionally, around 86.0% of incomplete incident reports have both partially-redacted Block information AND specific Geolocational data (X/Y Coordinates or Latitude/Longitude), defeating the purpose of obscuring Block data. "
                    "Together, our findings suggest that the overwhelming redaction of Ward and Community Area information is NOT for preserving privacy.",
                "tables": [
                    "q10_blocks_missing_ward_or_community",
                    "q10_blocks_with_ward_and_community",
                    "q10_unknown_terminal_blocks",
                    "q10_blocks_with_xy",
                    "q10_block_locations",
                ],
                "analysis": [
                    "Administrative Boundary Omissions: Of the 718,796 records containing at least one missing field, ~85.5% lack Ward codes (614,772) and ~85.4% lack Community Area codes (613,681), even though every entry retains a partially redacted Block address.",
                    "Comparison to Complete Records: Unlike complete records where administrative fields either do not exist (e.g., 0000X Unknown Ave) or fall cleanly inside a single ward (e.g., 033XX W Fillmore St), incomplete records omit boundaries even when exact coordinates are present.",
                    "Privacy Paradox: Roughly 86.0% of incomplete entries include both partially redacted Block addresses and exact X/Y or Latitude/Longitude coordinates, allowing the exact block digits to be inferred and showing that Ward/Community Area omissions are not driven by privacy protection."
                ]
            },
            {
                "id": "q11",
                "number": "Question 11",
                "title": "Co-Occurrence of Missing Attributes per Record",
                "label": "Question 11: Co-Occurrence of Missing Attributes per Record",
                "summary": "Examine how often multiple geolocation and administrative attributes are missing simultaneously within individual crime reports.",
                "tags": ["Null Patterns", "Schema Integrity", "Record Audit"],
                "headline": "Geolocational attributes (X Coordinate, Y Coordinate, Latitude, Longitude, and Location) tend to be missing together.",
                "tables": ["q11_missing_attribute_distribution"],
                "analysis": [
                    "All-or-Nothing Spatial Omissions: Across all 718,796 incomplete records, geolocational attributes (X Coordinate, Y Coordinate, Latitude, Longitude, and Location) never drop independently. Whenever one spatial field is missing (100,839 records), all five are missing in equal proportions.",
                    "Multi-Attribute Clustering: Records missing 1 or 2 attributes (603,065 and 14,889 rows) almost exclusively lack Ward and Community Area codes, whereas missing geolocation fields first appear in records missing 5 or more attributes simultaneously (85,683 rows with 5 missing; 6,061 with 6; 9,094 with 7).",
                    "Geometric Interdependence: Because Location is formatted directly from Latitude and Longitude and Illinois State Plane X/Y coordinates convert directly to Lat/Long, partial spatial data cannot exist unless the entire geocoding step failed or was withheld."
                ]
            },
            {
                "id": "q12",
                "number": "Question 12",
                "title": "Crime Types Associated with Missing Geolocational Data",
                "label": "Question 12: Crime Types Associated with Missing Geolocational Data",
                "summary": "Identify which specific offense types and incident descriptions disproportionately lack latitude, longitude, or community area coordinates.",
                "tags": ["Missing Coordinates", "Offense Bias", "Geolocation"],
                "headline": "Deceptive practices (23.2%) and non-motor vehicle thefts (21.8%) account for the largest shares of missing geolocation data, led by Financial Identity Theft over $300 (18.0%) where remote online offenses lack an initial physical scene.",
                "tables": ["q12_missing_geo_by_crime", "q12_missing_geo_by_description"],
                "analysis": [
                    "Primary Offense Breakdown: Among the 100,839 records missing geolocational attributes, Deceptive Practice accounts for 23.2% (23,437), followed by non-motor vehicle Theft at 21.8% (21,962), Narcotics at 12.9% (12,976), and Battery at 7.3% (7,328).",
                    "Remote Identity Theft Effect: Financial Identity Theft over $300 represents roughly 18.0% of all missing-geolocation entries (13,921 under Deceptive Practice plus 4,259 under Theft), as online or remote fraud often lacks a physical crime scene when initial reports are filed.",
                    "Unexplained Property Theft Gaps: General Theft $500 and under (6,159; ~6.1%) and Over $500 (5,460; ~5.4%) are the next largest contributors. Despite involving physical property thefts that retain Block data, this points to either confidential case handling or incomplete initial geocoding."
                ]
            }
        ]
    }
}
