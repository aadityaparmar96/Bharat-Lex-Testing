# BharatLex pilot report

Files tested: 840 (random sample, seed 7)

## Summary

- Gate: pass 739, review 78, reject 23
- Units produced (pass + review files): 7967 from 817 documents
- Units inside 500-2000 words: 7927 of 7967 (99%)
- Files with any quality flag: 472
- Duplicate titles inside the sample: 27 -> the minimum wages act, 1948; the assisted reproductive technology (regulation) act, 2021; the control of national highways (land and traffic) act, 2002; the dissolution of muslim marriages act, 1939; the protection of women from domestic violence act, 2005

## Per file

| file | gate | pages | words | clean | units (words) | sections found | flags | title |
|---|---|---|---|---|---|---|---|---|
| A2016-2.pdf | pass | 51 | 28272 | 28163 | 23 (1319/1291/1187/1435/1362/1152/1191/1233…) | 1.0 | chunk0_ends_mid_sentence, chunk2_ends_mid_sentence, chunk22_ends_mid_sentence | 1 The Juvenile Justice (Care and Protection of Children) Act |
| a1836-10.pdf | review | 1 | 555 | 555 | 1 (555) | - | review | BENGAL INDIGO CONTRACTS ACT, 1836 |
| a1838-5.pdf | pass | 12 | 4195 | 3739 | 3 (1187/1232/1320) | 1.0 | chunk2_ends_mid_sentence | THE BENGAL BONDED WAREHOUSE ASSOCIATION ACT, 1838 |
| a1839-07.pdf | pass | 2 | 505 | 505 | 1 (505) | 1.0 | - | THE MADRAS RENT AND REVENUE SALES ACT, 1839 |
| a1842-13.pdf | reject | 3 | 1190 | 1190 | 0 () | - | - | no_legislative_structure,no_title |
| a1842-17.pdf | review | 1 | 218 | 218 | 1 (218) | - | short(<500), review | THE REVENUE COMMISSIONERS, BOMBAY ACT, 1842 |
| a1846-3.pdf | reject | 2 | 662 | 662 | 0 () | - | - | no_legislative_structure,no_title |
| a1848-20.pdf | review | 1 | 598 | 598 | 1 (598) | - | review | ATTENDANCE ACT, 1848 |
| a1849-10.pdf | reject | 1 | 443 | 443 | 0 () | - | - | too_short,no_legislative_structure,no_title |
| a1850-25.pdf | review | 2 | 340 | 340 | 1 (340) | 1.0 | short(<500), review | THE FORFEITED DEPOSITS ACT, 1850 |
| a1850-26.pdf | pass | 3 | 1545 | 1545 | 1 (1545) | 0.86 | missing_sections? | THE IMPROVEMENTS IN TOWNS ACT, 1850 |
| a1851-12.pdf | pass | 3 | 1782 | 1782 | 1 (1782) | 0.83 | missing_sections? | THE MADRAS CITY LAND REVENUE ACT, 1851 |
| a1851-8.pdf | pass | 4 | 1814 | 1814 | 1 (1812) | 1.0 | chunk0_oversize | THE INDIAN TOLLS ACT, 1851 |
| a1852-11.pdf | pass | 8 | 4483 | 4483 | 4 (1337/1250/1350/546) | 1.0 | chunk0_ends_mid_sentence, chunk1_ends_mid_sentence, chunk3_ends_mid_sentence | THE BOMABY RENT-FREE ESTATES ACT, 1852 |
| a1852-14.pdf | reject | 1 | 195 | 195 | 0 () | - | - | too_short,no_legislative_structure,no_title |
| a1853-06.pdf | pass | 2 | 1361 | 1361 | 1 (1361) | - | - | THE RENT RECOVERY ACT, 1853 |
| a1853-11.pdf | pass | 3 | 928 | 928 | 1 (928) | 0.56 | missing_sections? | THE SHORE NUISANCES (BOMBAY AND KOTABA) ACT, 1853 |
| a1854-16.pdf | review | 2 | 291 | 291 | 1 (291) | - | short(<500), review | THE POLICE, AGRA ACT, 1854 |
| a1855-12.pdf | review | 3 | 977 | 977 | 1 (977) | - | review | SUITS ACT, 1855 |
| a1855-13.pdf | pass | 3 | 845 | 845 | 1 (845) | 1.0 | - | THE FATAL ACCIDENTS ACT, 1855 |
| a1855-32.pdf | pass | 7 | 5175 | 5175 | 4 (1537/1045/1057/1535) | 0.67 | missing_sections?, chunk1_mid_section_start, chunk2_mid_section_start, chunk3_mid_section_start, chunk3_ends_mid_sentence | THE BENGAL EMBANKMENT ACT, 1855 |
| a1856-18.pdf | review | 2 | 386 | 386 | 1 (386) | - | short(<500), review | IndiaCode THE CALCUTTA LAND – REVENUE ACT, 1856 ACT NO.  18  |
| a1857-4.pdf | pass | 5 | 2381 | 2381 | 2 (1317/1064) | 1.0 | chunk1_mid_section_start, chunk1_ends_mid_sentence | THE TOBACCO DUTY (TOWN OF BOMBAY) ACT, 1857 |
| a1859-05.pdf | review | 2 | 470 | 470 | 1 (470) | - | short(<500), review | THE BENGAL GHATWALI LAND ACT, 1859 |
| a1859-11.pdf | pass | 16 | 10114 | 10114 | 10 (549/1081/1075/1070/1086/1062/1101/1190…) | 0.97 | chunk2_mid_section_start, chunk3_mid_section_start, chunk4_mid_section_start, chunk5_mid_section_start, chunk6_mid_section_start, chunk8_mid_section_start, chunk9_mid_section_start, chunk9_ends_mid_sentence | THE BENGAL LAND REVENUE SALES ACT, 1859 |
| a1859-24.pdf | pass | 12 | 7416 | 7416 | 7 (1526/1050/803/1066/972/1086/912) | 1.0 | chunk1_mid_section_start, chunk2_mid_section_start, chunk4_mid_section_start, chunk5_mid_section_start, chunk6_mid_section_start, chunk6_ends_mid_sentence | THE MADRAS DISTRICT POLICE ACT, 1859 |
| a1860-21.pdf | pass | 29 | 17532 | 17532 | 15 (1187/1355/1382/1411/1247/507/1419/1125…) | 0.94 | chunk14_ends_mid_sentence | THE SOCIETIES REGISTRATION ACT, 1860 |
| a1861-16.pdf | pass | 6 | 3123 | 3123 | 3 (1133/1152/833) | 1.0 | chunk2_ends_mid_sentence | THE STAGE-CARRIAGES ACT, 1861 |
| a1861-5.pdf | pass | 18 | 9259 | 9259 | 8 (1338/1217/1112/1136/1125/1108/1107/1106) | - | chunk7_ends_mid_sentence | THE POLICE ACT, 1861 |
| a1863-19.pdf | pass | 12 | 6934 | 6934 | 6 (1260/1418/1080/1084/1073/1019) | 1.0 | chunk0_ends_mid_sentence, chunk1_ends_mid_sentence, chunk3_mid_section_start, chunk4_mid_section_start, chunk5_mid_section_start, chunk5_ends_mid_sentence | THE PARTITION OF REVENUE-PAYING ESTATES ACT, 1863 |
| a1863-20.pdf | pass | 8 | 4202 | 4202 | 4 (1107/1255/1110/728) | 0.56 | missing_sections?, chunk1_ends_mid_sentence, chunk3_ends_mid_sentence | THE RELIGIOUS ENDOWMENTS ACT, 1863 |
| a1863-23.pdf | pass | 7 | 3883 | 3883 | 3 (1486/636/1761) | 1.0 | chunk2_ends_mid_sentence | THE WASTE LANDS (CLAIMS) ACT, 1863 |
| a1864-15.pdf | pass | 2 | 858 | 858 | 1 (858) | 1.0 | - | THE INDIAN TOLLS ACT, 1864 |
| a1867-03.pdf | pass | 6 | 3233 | 3233 | 3 (1128/1101/999) | 1.0 | chunk0_ends_mid_sentence, chunk2_ends_mid_sentence | THE PUBLIC GAMBLING ACT, 1867 |
| a1867-22.pdf | review | 6 | 2649 | 2478 | 2 (1329/1149) | 0.89 | missing_sections?, review, chunk1_ends_mid_sentence | Repeal of Bengal Regulation 14 of 1807, section 11. Clause 5 |
| a1869-1.pdf | pass | 13 | 6236 | 6236 | 6 (1178/1102/998/1120/1239/599) | 0.97 | chunk5_ends_mid_sentence | THE OUDH ESTATES ACT, 1869. |
| a1869-14.pdf | pass | 8 | 4098 | 3871 | 3 (1131/1140/1600) | 1.0 | chunk2_ends_mid_sentence | Sittings of Courts. Vacation. SCHEDULE.—[Repealed.]. IndiaCo |
| a1869-4.pdf | pass | 23 | 11241 | 11241 | 10 (1108/1286/1348/1103/1107/1116/1150/1113…) | 0.34 | missing_sections?, chunk3_ends_mid_sentence, chunk4_ends_mid_sentence, chunk9_ends_mid_sentence | THE DIVORCE ACT, 1869 |
| a1870-24.pdf | pass | 6 | 2833 | 2833 | 3 (1141/1162/530) | 1.0 | chunk2_ends_mid_sentence | tion of Courts in Oudh in respect of certain suits. IndiaCod |
| a1871-1.pdf | pass | 17 | 7421 | 7315 | 6 (1102/1120/1350/1206/1157/1380) | - | chunk0_ends_mid_sentence, chunk2_ends_mid_sentence, chunk3_ends_mid_sentence, chunk5_ends_mid_sentence | The Cattle-Trespass Act, 1871 |
| a1871-21.pdf | pass | 2 | 541 | 541 | 1 (541) | 0.88 | missing_sections? | THE DEHRA DUN ACT, 1871 |
| a1871-23.pdf | pass | 6 | 2573 | 2573 | 2 (1115/1458) | 0.08 | missing_sections?, chunk1_ends_mid_sentence | ment to make rules. 16. Laying of rules. [SCHEDULE.][Repeale |
| a1872-04.pdf | pass | 13 | 4386 | 4274 | 4 (1117/1175/1163/818) | 1.0 | chunk0_ends_mid_sentence, chunk3_ends_mid_sentence | THE PUNJAB LAWS ACT, 1872 |
| a1872-15.pdf | pass | 26 | 11631 | 11476 | 10 (1102/1180/1144/1135/1149/1240/1100/1211…) | 1.0 | chunk9_ends_mid_sentence | THE INDIAN CHRISTIAN MARRIAGE ACT, 1872 |
| a1872-9.pdf | pass | 53 | 30719 | 29980 | 25 (1105/1381/1103/1214/1129/1288/1108/1103…) | 0.85 | missing_sections?, chunk2_ends_mid_sentence, chunk4_ends_mid_sentence, chunk10_ends_mid_sentence, chunk14_mid_section_start, chunk18_ends_mid_sentence, chunk21_ends_mid_sentence, chunk23_ends_mid_sentence, chunk24_ends_mid_sentence | THE INDIAN CONTRACT ACT, 1872 |
| a1873-03.pdf | pass | 8 | 3212 | 3043 | 3 (1111/1127/804) | 1.0 | chunk2_ends_mid_sentence | n proceedings. 30. Vacation. SCHEDULE . — [Repealed]. IndiaC |
| a1873-05.pdf | pass | 10 | 4013 | 3723 | 3 (1166/1101/1456) | 1.0 | chunk2_ends_mid_sentence | THE GOVERNMENT SAVINGS PROMOTION ACT, 1873 |
| a1874-03.pdf | pass | 4 | 2043 | 2043 | 2 (1250/793) | 0.23 | missing_sections?, chunk1_ends_mid_sentence | bility for wife’s breach of trust or devastation. IndiaCode  |
| acquisition-rehabilitation-and-res | pass | 59 | 29105 | 29024 | 25 (1107/1220/1090/1293/1266/1107/1005/1144…) | 1.0 | chunk3_mid_section_start, chunk4_ends_mid_sentence, chunk24_ends_mid_sentence | Fair Compensation and Transparency in Land Acquisition, Reha |
| coastal-aquaculture-authority-act- | pass | 16 | 8096 | 8096 | 7 (1235/1178/1097/1204/1155/1113/1109) | 1.0 | - | THE COASTAL AQUACULTURE AUTHORITY ACT, 2005 |
| income-tax-act-2025.en.pdf | review | 686 | 283225 | 283020 | 243 (1154/540/1294/1248/1492/1076/1088/1062…) | - | review, chunk1_mid_section_start, chunk2_ends_mid_sentence, chunk5_mid_section_start, chunk6_mid_section_start, chunk7_mid_section_start, chunk8_mid_section_start, chunk12_mid_section_start, chunk13_mid_section_start, chunk19_ends_mid_sentence, chunk23_ends_mid_sentence, chunk38_ends_mid_sentence, chunk40_ends_mid_sentence, chunk43_mid_section_start, chunk43_ends_mid_sentence, chunk45_mid_section_start, chunk46_mid_section_start, chunk56_mid_section_start, chunk63_mid_section_start, chunk65_ends_mid_sentence, chunk75_ends_mid_sentence, chunk76_ends_mid_sentence, chunk81_ends_mid_sentence, chunk91_ends_mid_sentence, chunk100_mid_section_start, chunk101_mid_section_start, chunk102_ends_mid_sentence, chunk104_ends_mid_sentence, chunk106_ends_mid_sentence, chunk110_ends_mid_sentence, chunk119_mid_section_start, chunk126_ends_mid_sentence, chunk129_ends_mid_sentence, chunk139_ends_mid_sentence, chunk141_ends_mid_sentence, chunk145_ends_mid_sentence, chunk155_ends_mid_sentence, chunk161_ends_mid_sentence, chunk173_ends_mid_sentence, chunk174_ends_mid_sentence, chunk182_ends_mid_sentence, chunk199_ends_mid_sentence, chunk208_mid_section_start, chunk213_ends_mid_sentence, chunk215_ends_mid_sentence, chunk216_ends_mid_sentence, chunk219_ends_mid_sentence, chunk222_ends_mid_sentence, chunk227_mid_section_start, chunk227_ends_mid_sentence, chunk229_ends_mid_sentence, chunk234_ends_mid_sentence, chunk235_ends_mid_sentence, chunk240_ends_mid_sentence, chunk241_ends_mid_sentence | INCOME-TAX ACT, 2025 |
| income-tax-rules-2026.en.pdf | review | 976 | 365310 | 344231 | 294 (1294/1158/1328/1013/1084/1360/1153/1176…) | 1.0 | review, chunk2_ends_mid_sentence, chunk5_mid_section_start, chunk11_ends_mid_sentence, chunk30_mid_section_start, chunk30_ends_mid_sentence, chunk31_ends_mid_sentence, chunk32_ends_mid_sentence, chunk33_ends_mid_sentence, chunk36_mid_section_start, chunk36_ends_mid_sentence, chunk38_ends_mid_sentence, chunk39_ends_mid_sentence, chunk54_mid_section_start, chunk56_ends_mid_sentence, chunk57_ends_mid_sentence, chunk59_mid_section_start, chunk63_ends_mid_sentence, chunk67_mid_section_start, chunk68_mid_section_start, chunk72_mid_section_start, chunk85_mid_section_start, chunk86_mid_section_start, chunk94_ends_mid_sentence, chunk98_mid_section_start, chunk99_mid_section_start, chunk100_mid_section_start, chunk101_mid_section_start, chunk102_mid_section_start, chunk103_mid_section_start, chunk104_mid_section_start, chunk105_mid_section_start, chunk107_mid_section_start, chunk109_mid_section_start, chunk110_mid_section_start, chunk111_mid_section_start, chunk112_mid_section_start, chunk113_mid_section_start, chunk114_mid_section_start, chunk115_mid_section_start, chunk116_mid_section_start, chunk117_mid_section_start, chunk119_mid_section_start, chunk121_mid_section_start, chunk122_mid_section_start, chunk124_mid_section_start, chunk125_mid_section_start, chunk129_ends_mid_sentence, chunk133_ends_mid_sentence, chunk135_mid_section_start, chunk144_ends_mid_sentence, chunk151_ends_mid_sentence, chunk155_ends_mid_sentence, chunk157_ends_mid_sentence, chunk158_ends_mid_sentence, chunk160_ends_mid_sentence, chunk161_ends_mid_sentence, chunk164_ends_mid_sentence, chunk165_ends_mid_sentence, chunk166_ends_mid_sentence, chunk168_ends_mid_sentence, chunk170_ends_mid_sentence, chunk176_ends_mid_sentence, chunk181_ends_mid_sentence, chunk188_ends_mid_sentence, chunk190_ends_mid_sentence, chunk191_ends_mid_sentence, chunk194_ends_mid_sentence, chunk202_mid_section_start, chunk203_mid_section_start, chunk203_ends_mid_sentence, chunk204_ends_mid_sentence, chunk207_ends_mid_sentence, chunk208_ends_mid_sentence, chunk209_ends_mid_sentence, chunk210_ends_mid_sentence, chunk212_ends_mid_sentence, chunk213_ends_mid_sentence, chunk214_ends_mid_sentence, chunk217_ends_mid_sentence, chunk219_ends_mid_sentence, chunk220_ends_mid_sentence, chunk223_ends_mid_sentence, chunk228_mid_section_start, chunk229_mid_section_start, chunk229_ends_mid_sentence, chunk231_mid_section_start, chunk232_mid_section_start, chunk233_mid_section_start, chunk234_ends_mid_sentence, chunk236_ends_mid_sentence, chunk238_ends_mid_sentence, chunk243_ends_mid_sentence, chunk248_mid_section_start, chunk249_ends_mid_sentence, chunk252_ends_mid_sentence, chunk253_ends_mid_sentence, chunk257_mid_section_start, chunk259_ends_mid_sentence, chunk261_ends_mid_sentence, chunk264_ends_mid_sentence, chunk268_ends_mid_sentence, chunk269_ends_mid_sentence, chunk270_ends_mid_sentence, chunk273_ends_mid_sentence, chunk278_ends_mid_sentence, chunk279_ends_mid_sentence, chunk280_ends_mid_sentence, chunk284_ends_mid_sentence, chunk288_ends_mid_sentence, chunk289_ends_mid_sentence, chunk290_ends_mid_sentence, chunk292_ends_mid_sentence, chunk293_ends_mid_sentence | Income-tax Rules, 2026 |
| sec-2-the-minimum-wages-act-1948.e | pass | 49 | 19888 | 19361 | 17 (1001/1369/1228/1420/1278/707/1276/1232…) | 1.0 | chunk13_ends_mid_sentence, chunk15_ends_mid_sentence, chunk16_ends_mid_sentence | The Minimum Wages Act, 1948 |
| the-aadhaar-targeted-delivery-of-f | pass | 25 | 12370 | 12370 | 10 (1056/1350/1269/1336/1245/1120/1123/1189…) | 1.0 | chunk5_ends_mid_sentence, chunk6_ends_mid_sentence | THE AADHAAR (TARGETED DELIVERY OF FINANCIAL AND OTHER SUBSID |
| the-acquired-territories-merger-ac | pass | 8 | 2566 | 2566 | 2 (1189/1377) | 1.0 | - | THE ACQUIRED TERRITORIES (MERGER) ACT, 1960 |
| the-additional-emoluments-compulso | pass | 10 | 6565 | 6565 | 5 (1480/1143/1174/1215/1553) | 0.41 | missing_sections?, chunk1_ends_mid_sentence | THE ADDITIONAL EMOLUMENTS (COMPULSORY DEPOSIT) ACT, 1974 |
| the-administrative-tribunals-act-1 | pass | 18 | 10412 | 10412 | 9 (1256/1149/1227/1105/1341/1323/1110/1109…) | 1.0 | chunk1_ends_mid_sentence | THE ADMINISTRATIVE TRIBUNALS ACT, 1985 |
| the-admiralty-jurisdiction-and-set | pass | 8 | 4184 | 4184 | 4 (957/1465/1107/655) | 1.0 | - | r to remove difficulties. 2 THE ADMIRALTY (JURISDICTION AND  |
| the-advocates-act-1961.en.pdf | pass | 36 | 20233 | 20233 | 17 (1272/1204/1217/1167/1102/1257/1130/1164…) | 1.0 | chunk8_ends_mid_sentence, chunk13_ends_mid_sentence, chunk16_ends_mid_sentence | THE ADVOCATES ACT, 1961 |
| the-advocates-amendment-act-1976.e | pass | 4 | 964 | 964 | 1 (949) | 1.0 | - | THE ADVOCATES (AMENDMENT) ACT, 1961 |
| the-advocates-welfare-fund-act-200 | pass | 19 | 8110 | 7966 | 7 (1131/1229/1115/1176/1114/1330/871) | 1.0 | chunk6_ends_mid_sentence | 1 The Advocates’ Welfare Fund Act, 2001 ( ACT NO. 45 OF 2001 |
| the-african-development-bank-act-1 | pass | 6 | 1701 | 1701 | 1 (1701) | 1.0 | - | THE AFRICAN DEVELOPMENT BANK ACT, 1983 |
| the-african-development-fund-act-1 | pass | 6 | 1738 | 1738 | 1 (1738) | 1.0 | - | THE AFRICAN DEVELOPMENT FUND ACT, 1982 |
| the-agricultural-and-processed-foo | pass | 19 | 7417 | 7198 | 6 (1465/1467/1135/1236/1119/776) | 1.0 | - | Development Authority Act, 1985 |
| the-agriculturists-loans-act-1884. | pass | 3 | 924 | 924 | 1 (924) | 1.0 | - | THE AGRICULTURISTS' LOANS ACT, 1884 |
| the-air-force-act-1950.en.pdf | pass | 55 | 25686 | 25566 | 22 (1102/1208/1142/1249/1138/1189/1102/1186…) | 1.0 | chunk0_ends_mid_sentence, chunk2_ends_mid_sentence, chunk5_ends_mid_sentence, chunk8_ends_mid_sentence | The Air Force Act, 1950 |
| the-airports-authority-of-india-ac | pass | 25 | 13583 | 13459 | 11 (1350/1124/1333/1139/1106/1147/1287/1102…) | 1.0 | chunk5_ends_mid_sentence | The Airports Authority of India Act, 1994 |
| the-airports-economic-regulatory-a | pass | 18 | 8699 | 8699 | 8 (1132/1109/1141/1180/1251/1105/1192/588) | 1.0 | chunk7_ends_mid_sentence | THE AIRPORTS ECONOMIC REGULATORY AUTHORITY OF INDIA ACT, 200 |
| the-ajmer-tenancy-and-land-records | pass | 60 | 31114 | 30921 | 27 (1100/933/1043/1172/1107/1239/1154/1197…) | 1.0 | chunk3_mid_section_start, chunk8_ends_mid_sentence, chunk17_ends_mid_sentence, chunk22_ends_mid_sentence, chunk23_ends_mid_sentence, chunk24_ends_mid_sentence, chunk25_ends_mid_sentence | The Ajmer Tenancy and Land Records Act, 1950 |
| the-aligarh-muslim-university-act- | pass | 16 | 7896 | 7896 | 7 (1118/1153/1111/1129/1196/1135/1050) | 0.98 | chunk3_ends_mid_sentence, chunk5_ends_mid_sentence | THE ALIGARH MUSLIM UNIVERSITY ACT, 1920 |
| the-all-india-council-for-technica | pass | 12 | 4646 | 4646 | 4 (1207/1333/1245/861) | 1.0 | - | THE ALL INDIA COUNCIL FOR TECHNICAL EDUCATION ACT, 1987 |
| the-all-india-institute-of-medical | pass | 12 | 6697 | 6697 | 6 (1125/1496/1102/1102/1129/743) | 1.0 | - | THE ALL-INDIA INSTITUTES OF MEDICAL SCIENCE ACT, 1956 |
| the-all-india-services-act-1951.en | pass | 5 | 1155 | 1042 | 1 (1042) | 1.0 | - | The All-India Services Act, 1951 |
| the-allotment-of-houses-under-cont | pass | 6 | 1803 | 1803 | 1 (1802) | 0.8 | missing_sections?, chunk0_oversize | THE ESTATE DEPARTMENT ACT, 2016 |
| the-amendments-proposed-in-the-per | pass | 87 | 20818 | 20636 | 16 (1499/1433/1207/1305/1125/1235/1174/1191…) | 0.58 | missing_sections?, chunk0_ends_mid_sentence, chunk1_ends_mid_sentence, chunk2_ends_mid_sentence, chunk3_ends_mid_sentence, chunk4_ends_mid_sentence, chunk5_ends_mid_sentence, chunk9_ends_mid_sentence, chunk10_ends_mid_sentence, chunk11_ends_mid_sentence, chunk12_ends_mid_sentence, chunk13_ends_mid_sentence, chunk14_ends_mid_sentence | Amendments proposed in the Persons with Disabilities Act, 19 |
| the-anand-marriage-act-1909.en.pdf | pass | 3 | 652 | 652 | 1 (652) | 1.0 | - | THE ANAND MARRIAGE ACT, 1909 |
| the-ancient-monuments-and-archaeol | pass | 24 | 11173 | 11173 | 9 (1413/1357/1261/1194/1353/1437/1171/1101…) | 1.0 | chunk6_ends_mid_sentence | savings. 4 THE ANCIENT MONUMENTS AND ARCHAEOLOGICAL SITES AN |
| the-ancient-monuments-archaeologic | pass | 25 | 10464 | 10084 | 8 (1002/1222/1209/1395/1173/1451/1194/1426) | 0.04 | missing_sections?, chunk3_ends_mid_sentence, chunk6_ends_mid_sentence, chunk7_ends_mid_sentence | Sites and Remains Act, 1958 |
| the-ancient-monuments-preservation | pass | 11 | 4967 | 4967 | 4 (1210/1113/1270/1373) | 1.0 | - | THE ANCIENT MONUMENTS PRESERVATION ACT, 1904 |
| the-andhra-state-act-1953.en.pdf | pass | 44 | 15673 | 14554 | 12 (1129/1244/1126/1129/1144/1184/1103/1486…) | 1.0 | chunk6_ends_mid_sentence, chunk9_ends_mid_sentence | The Andhra Act, 1953 |
| the-anti-apartheid-united-nations- | pass | 3 | 1036 | 1036 | 1 (1036) | 1.0 | - | THE ANTI-APARTHEID (UNITED NATIONS CONVENTION) ACT, 1981 |
| the-anti-hijacking-act-2016.en.pdf | pass | 8 | 3843 | 3843 | 3 (1327/1222/1292) | 1.0 | - | THE ANTI-HIJACKING ACT, 2016 |
| the-anusandhan-national-research-f | pass | 11 | 4915 | 4915 | 4 (1107/1253/1166/1387) | 1.0 | chunk0_ends_mid_sentence, chunk3_ends_mid_sentence | THE ANUSANDHAN NATIONAL RESEARCH FOUNDATION ACT, 2023 |
| the-apprentices-act-1961.en.pdf | pass | 26 | 11999 | 11999 | 10 (1348/1129/1229/1171/1102/1159/1106/1102…) | 1.0 | chunk1_ends_mid_sentence, chunk5_ends_mid_sentence | The Apprentices Act, 1961 |
| the-apprenticeship-act-1961-centra | reject | 28 | 6105 | 41 | 0 () | - | - | garbled_text,no_title |
| the-architects-act-1972.en.pdf | pass | 17 | 7922 | 7844 | 7 (1225/1277/1102/1107/1135/1107/885) | 1.0 | chunk1_ends_mid_sentence | The Architects Act, 1972 |
| the-armed-forces-emergency-duties- | pass | 2 | 646 | 646 | 1 (645) | 1.0 | - | THE ARMED FORCES (EMERGENCY DUTIES) ACT, 1947 |
| the-armed-forces-special-powers-ac | pass | 3 | 940 | 940 | 1 (939) | 1.0 | - | THE ARMED FORCES (SPECIAL POWERS) ACT, 1958 |
| the-armed-forces-tribunal-act-2007 | pass | 14 | 7265 | 7265 | 6 (1120/1143/1116/1254/1148/1483) | 1.0 | - | THE ARMED FORCES TRIBUNAL ACT, 2007 |
| the-arms-act-1959.en.pdf | pass | 26 | 13048 | 13048 | 12 (1270/1137/1115/1106/1135/984/1145/1059…) | 1.0 | chunk5_ends_mid_sentence, chunk6_ends_mid_sentence | THE ARMS ACT, 1959 |
| the-army-act-1950.en.pdf | pass | 51 | 27013 | 26888 | 23 (1105/1388/1186/1124/1109/1220/1124/1198…) | 1.0 | chunk19_ends_mid_sentence | The Army Act, 1950 |
| the-army-and-air-force-disposal-of | pass | 10 | 3849 | 3727 | 4 (745/1121/1235/626) | 1.0 | - | THE ARMY AND AIR FORCE (DISPOSAL OF PRIVATE PROPERTY) ACT, 1 |
| the-arya-marriage-validation-act-1 | review | 2 | 287 | 287 | 1 (287) | - | short(<500), review | THE ARYA MARRIAGE VALIDATION ACT, 1937 |
| the-asiatic-society-act-1984.en.pd | pass | 5 | 2553 | 2553 | 2 (1296/1256) | 1.0 | chunk0_ends_mid_sentence | THE ASIATIC SOCIETY ACT, 1984 |
| the-assisted-reproductive-technolo | pass | 24 | 8785 | 8785 | 8 (1163/1228/1161/1328/1217/959/1109/620) | 1.0 | - | THE ASSISTED REPRODUCTIVE TECHNOLOGY (REGULATION) ACT, 2021 |
| the-assisted-reproductive-technolo | pass | 24 | 8785 | 8785 | 8 (1163/1228/1161/1328/1217/959/1109/620) | 1.0 | - | THE ASSISTED REPRODUCTIVE TECHNOLOGY (REGULATION) ACT, 2021 |
| the-assumption-of-management-of-es | review | 2 | 405 | 405 | 1 (404) | - | short(<500), review | too_short,no_title |
| the-atomic-energy-act-1962.en.pdf | pass | 15 | 8537 | 8537 | 7 (1208/1236/1431/1154/1362/1305/841) | 1.0 | - | THE ATOMIC ENERGY ACT, 1962 |
| the-auroville-foundation-act-1988. | pass | 16 | 6658 | 6587 | 5 (1458/1307/1134/1162/1526) | 1.0 | chunk1_ends_mid_sentence, chunk4_ends_mid_sentence | The Auroville Foundation Act, 1988 |
| the-authoritative-texts-central-la | review | 2 | 411 | 411 | 1 (411) | - | short(<500), review | THE AUTHORITATIVE TEXTS (CENTRAL LAWS) ACT, 1973 |
| the-babasaheb-bhimrao-ambedkar-uni | pass | 34 | 16045 | 16045 | 13 (1150/1459/1280/1115/1479/1393/1134/1387…) | 1.0 | chunk4_ends_mid_sentence, chunk5_ends_mid_sentence, chunk6_ends_mid_sentence, chunk7_ends_mid_sentence, chunk8_ends_mid_sentence, chunk9_ends_mid_sentence, chunk10_ends_mid_sentence, chunk11_ends_mid_sentence | The Babasaheb Bhimrao Ambedkar University Act, 1994 |
| the-balugaon-notified-area-council | pass | 3 | 753 | 753 | 1 (753) | - | - | The Balugaon Notified Area Council (Extension of Terms of Of |
| the-banaras-hindu-university-act-1 | pass | 14 | 6544 | 6544 | 5 (1347/1198/1170/1228/1600) | 1.0 | - | THE BANARAS HINDU UNIVERSITY ACT, 1915 |
| the-bankers-books-evidence-act-189 | pass | 5 | 2061 | 2061 | 2 (1152/909) | 1.0 | - | court to be construed to be order made by specified officer. |
| the-banking-companies-acquisition- | pass | 28 | 13892 | 13569 | 11 (1478/1333/959/1348/993/1271/1239/1167…) | 1.0 | chunk1_ends_mid_sentence, chunk2_ends_mid_sentence, chunk5_ends_mid_sentence | 1 The Banking Companies (Acquisition and Transfer of Underta |
| the-banking-companies-acquisition- | pass | 25 | 12868 | 12797 | 10 (993/1319/1413/1299/1337/1294/1370/1430…) | 1.0 | chunk1_ends_mid_sentence, chunk4_ends_mid_sentence, chunk5_ends_mid_sentence, chunk8_ends_mid_sentence | The Banking Companies (Acquisition and Transfer of Undertaki |
| the-banking-regulation-act-1949.en | review | 112 | 60514 | 59513 | 50 (1100/1149/1113/1221/1134/1115/1215/1276…) | 1.0 | review, chunk3_ends_mid_sentence, chunk4_ends_mid_sentence, chunk11_ends_mid_sentence, chunk21_ends_mid_sentence, chunk27_ends_mid_sentence, chunk42_ends_mid_sentence, chunk44_ends_mid_sentence, chunk45_ends_mid_sentence, chunk46_ends_mid_sentence | The Banking Regulation Act, 1949 |
| the-bengal-military-police-act-189 | pass | 6 | 2215 | 2215 | 2 (1391/821) | 1.0 | - | THE BENGAL MILITARY POLICE ACT, 1892 |
| the-betwa-river-board-act-1976.en. | pass | 8 | 3652 | 3652 | 3 (1105/1124/1423) | 1.0 | - | THE BETWA RIVER BOARD ACT, 1976 |
| the-bharatiya-nagarik-suraksha-san | review | 279 | 127820 | 127820 | 110 (1100/1103/1108/1103/509/1196/1236/1345…) | - | review, chunk3_ends_mid_sentence, chunk16_ends_mid_sentence, chunk17_ends_mid_sentence, chunk21_ends_mid_sentence, chunk25_ends_mid_sentence, chunk28_ends_mid_sentence, chunk60_ends_mid_sentence, chunk63_ends_mid_sentence, chunk73_ends_mid_sentence, chunk77_ends_mid_sentence, chunk82_ends_mid_sentence, chunk87_mid_section_start, chunk88_mid_section_start, chunk89_mid_section_start, chunk90_mid_section_start, chunk91_mid_section_start, chunk91_ends_mid_sentence, chunk92_ends_mid_sentence, chunk94_mid_section_start, chunk94_ends_mid_sentence, chunk96_mid_section_start, chunk97_mid_section_start, chunk98_mid_section_start, chunk99_mid_section_start, chunk100_mid_section_start, chunk101_mid_section_start, chunk102_mid_section_start, chunk103_mid_section_start, chunk104_mid_section_start, chunk105_mid_section_start, chunk106_mid_section_start, chunk107_mid_section_start, chunk108_mid_section_start, chunk109_mid_section_start, chunk109_ends_mid_sentence | no_title,oversized_bundle |
| the-bharatiya-nyaya-sanhita-2023.e | review | 112 | 68011 | 67409 | 59 (1111/1105/1358/1010/1227/1142/1111/1108…) | 1.0 | review, chunk4_mid_section_start, chunk15_ends_mid_sentence, chunk35_ends_mid_sentence, chunk44_ends_mid_sentence, chunk46_ends_mid_sentence, chunk47_ends_mid_sentence, chunk49_ends_mid_sentence, chunk50_ends_mid_sentence, chunk56_ends_mid_sentence, chunk58_mid_section_start | 1 The Bharatiya Nyaya Sanhita, 2023 ( ACT NO. 45 OF 2023 |
| the-bharatiya-sakshya-adhiniyam-20 | pass | 54 | 28632 | 28350 | 25 (1106/1347/1393/1081/1356/1176/608/1148…) | 1.0 | chunk6_ends_mid_sentence, chunk13_ends_mid_sentence, chunk17_ends_mid_sentence | 1 The Bharatiya Sakshya Adhiniyam, 2023 ( ACT NO. 47 OF 2023 |
| the-bhopal-gas-leak-disaster-proce | pass | 5 | 2084 | 2084 | 2 (1237/847) | 1.0 | - | THE BHOPAL GAS LEAK DISASTER (PROCESSING OF CLAIMS) ACT, 198 |
| the-bidhan-chandra-krishi-viswa-vi | review | 3 | 1339 | 1339 | 1 (1339) | 0.92 | review | TEMPORARY SUPERSESSION) ACT, 2012 |
| the-bilateral-netting-of-qualified | pass | 9 | 3194 | 3194 | 3 (1317/1208/667) | 1.0 | chunk1_ends_mid_sentence | CONTRACTS ACT, 2020 |
| the-bills-of-lading-act-2025.en.pd | pass | 6 | 1333 | 1333 | 1 (1333) | 1.0 | - | The Bills of Lading Act, 2025 |
| the-biological-diversity-act-2002. | pass | 25 | 13339 | 13339 | 12 (1104/1178/1108/1105/1131/1140/1141/1201…) | 1.0 | chunk1_ends_mid_sentence, chunk6_ends_mid_sentence, chunk7_ends_mid_sentence, chunk10_ends_mid_sentence | THE BIOLOGICAL DIVERSITY ACT, 2002 |
| the-bird-and-company-limited-acqui | pass | 14 | 6860 | 6675 | 6 (1115/1152/1205/1428/1118/657) | 1.0 | - | THE BIRD AND COMPANY LIMITED (ACQUISITION AND TRANSFER OF UN |
| the-birth-and-death-registration-a | reject | 7 | 5680 | 5680 | 0 () | - | - | no_legislative_structure,no_title |
| the-births-deaths-and-marriages-re | pass | 10 | 4952 | 4952 | 4 (1162/1126/1170/1494) | 1.0 | chunk3_ends_mid_sentence | THE BIRTHS, DEATHS AND MARRIAGES REGISTRATION ACT, 1886 |
| the-black-money-undisclosed-foreig | pass | 34 | 17835 | 17835 | 15 (1205/1257/1190/1452/1287/1239/1151/1125…) | 1.0 | - | IMPOSITION OF TAX ACT, 2015 |
| the-boilers-act-2025.en.pdf | pass | 22 | 9435 | 9435 | 8 (1277/1130/1370/1271/1144/1303/1114/825) | 1.0 | - | The Boilers Act, 2025 |
| the-bombay-reorganisation-act-1960 | pass | 54 | 19678 | 17660 | 16 (1241/1168/1144/1254/1245/941/1350/1114…) | 1.0 | chunk12_ends_mid_sentence | THE BOMBAY REORGANISATION ACT, 1960 |
| the-bonded-labour-system-abolition | pass | 8 | 4446 | 4446 | 4 (1130/1157/1113/1046) | 1.0 | - | THE BONDED LABOUR SYSTEM (ABOLITION) ACT, 1976 |
| the-border-security-force-act-1968 | pass | 33 | 19548 | 19548 | 17 (1111/1101/1266/1175/1216/1167/1162/1121…) | 1.0 | chunk0_ends_mid_sentence | THE BORDER SECURITY FORCE ACT, 1968 |
| the-brahmaputra-board-act-1980.en. | pass | 9 | 4650 | 4650 | 4 (1102/1344/1235/968) | 1.0 | - | THE BRAHMAPUTRA BOARD ACT, 1980 |
| the-british-india-corporation-limi | pass | 9 | 3706 | 3624 | 3 (1266/1172/1185) | 1.0 | - | The British India Corporation Limited (Acquisition of Shares |
| the-broach-and-kaira-incumbered-es | pass | 11 | 4819 | 4819 | 4 (1155/1175/1111/1378) | 0.98 | chunk3_ends_mid_sentence | THE BROACH AND KAIRA INCUMBERED ESTATES ACT, 1877 |
| the-building-and-other-constructio | pass | 22 | 11660 | 11660 | 10 (1493/1159/1270/1139/1180/1262/1140/1181…) | 1.0 | - | THE BUILDING AND OTHER CONSTRUCTION WORKERS (REGULATION OF E |
| the-buildings-and-other-constructi | pass | 24 | 11666 | 11666 | 10 (1136/1184/1316/1168/1103/1136/1124/1267…) | 0.98 | chunk9_ends_mid_sentence | Building and Other Construction Workers (Regulation of Emplo |
| the-bureau-of-indian-standards-act | pass | 18 | 9050 | 8868 | 8 (1489/996/1201/1054/1173/1265/1116/573) | 1.0 | chunk7_ends_mid_sentence | THE BUREAU OF INDIAN STANDARDS ACT, 2016 |
| the-cable-television-networks-regu | pass | 3 | 1159 | 1159 | 1 (1158) | - | - | Cable Television Networks(Regulation) Amendment Act, 2002 |
| the-calcutta-high-court-extension- | pass | 5 | 596 | 530 | 1 (530) | - | - | THE CALCUTTA HIGH COURT (EXTENSION OF JURISDICTION) ACT, 195 |
| the-calcutta-high-court-jurisdicti | pass | 5 | 2587 | 2587 | 2 (1321/1261) | - | chunk1_mid_section_start, chunk1_ends_mid_sentence | THE CALCUTTA HIGH COURT (JURISDICTIONAL LIMITS) ACT, 1919 |
| the-calcutta-metro-railway-operati | pass | 10 | 4404 | 4323 | 4 (1308/1157/1460/398) | 1.0 | - | Temporary Provisions Act, 1985 |
| the-calcutta-port-pilotage-act-194 | pass | 3 | 986 | 986 | 1 (986) | 1.0 | - | THE CALCUTTA PORT (PILOTAGE) ACT, 1948 |
| the-cantonments-act-2006.en.pdf | review | 122 | 69821 | 69400 | 58 (1103/1100/850/1083/1146/1344/1194/1237…) | 1.0 | review, chunk2_ends_mid_sentence, chunk4_mid_section_start, chunk15_ends_mid_sentence, chunk41_ends_mid_sentence, chunk42_ends_mid_sentence, chunk43_ends_mid_sentence, chunk49_ends_mid_sentence, chunk51_ends_mid_sentence | The Cantonments Act, 2006 |
| the-cardamom-act-1965.en.pdf | pass | 4 | 901 | 814 | 1 (813) | 1.0 | - | THE CARDAMOM ACT, 1965 |
| the-carriage-by-air-act-1972.en.pd | pass | 42 | 19754 | 17445 | 15 (1254/1164/1331/1104/1151/1167/1156/1192…) | 0.98 | - | The Carriage by Air Act, 1972 |
| the-carriage-by-road-act-2007.en.p | pass | 9 | 5118 | 5118 | 4 (795/1372/1271/1679) | 1.0 | chunk2_ends_mid_sentence, chunk3_ends_mid_sentence | THE CARRIAGE BY ROAD ACT, 2007 |
| the-carriage-of-goods-by-sea-act-2 | pass | 11 | 4638 | 4638 | 4 (1164/1199/1090/1184) | 1.0 | chunk2_mid_section_start, chunk3_mid_section_start | The Carriage of Goods by Sea Act, 2025 |
| the-census-act-1948.en.pdf | pass | 8 | 4902 | 4902 | 4 (1189/1111/1222/1379) | 1.0 | chunk2_ends_mid_sentence | THE CENSUS ACT, 1948 |
| the-central-agricultural-universit | pass | 31 | 14682 | 14602 | 12 (1453/1206/1370/1126/1477/1294/819/1160…) | 1.0 | chunk4_ends_mid_sentence, chunk5_ends_mid_sentence, chunk7_ends_mid_sentence, chunk8_ends_mid_sentence, chunk9_ends_mid_sentence, chunk10_ends_mid_sentence, chunk11_ends_mid_sentence | The Central Agricultural University Act, 1992. |
| the-central-armed-police-forces-ge | pass | 6 | 1759 | 1511 | 1 (1511) | 1.0 | - | THE CENTRAL ARMED POLICE FORCES (GENERAL ADMINISTRATION) ACT |
| the-central-boards-of-revenue-act- | pass | 4 | 1553 | 1553 | 1 (1553) | 1.0 | - | THE CENTRAL BOARDS OF REVENUE ACT, 1963 |
| the-central-educational-institutio | pass | 5 | 1813 | 1672 | 1 (1672) | 1.0 | - | Admission) Act, 2006. |
| the-central-educational-institutio | pass | 3 | 941 | 941 | 1 (941) | 1.0 | - | THE CENTRAL EDUCATIONAL INSTITUTIONS (RESERVATION IN TEACHER |
| the-central-goods-and-services-tax | review | 131 | 76115 | 76115 | 63 (1101/1213/1071/1103/1098/1497/1238/1143…) | 1.0 | review, chunk3_ends_mid_sentence, chunk9_ends_mid_sentence, chunk10_ends_mid_sentence, chunk12_ends_mid_sentence, chunk15_ends_mid_sentence, chunk18_ends_mid_sentence, chunk19_ends_mid_sentence, chunk25_ends_mid_sentence, chunk40_ends_mid_sentence, chunk54_mid_section_start, chunk54_ends_mid_sentence | The Central Goods and Services Tax Act, 2017 |
| the-central-goods-and-services-tax | pass | 9 | 4226 | 4226 | 4 (1168/1143/1191/724) | 0.23 | missing_sections?, chunk1_ends_mid_sentence, chunk3_ends_mid_sentence | An Act further to amend the Central Goods and Services Tax A |
| the-central-industrial-security-fo | pass | 10 | 5866 | 5866 | 5 (1138/1312/1281/1110/1023) | 1.0 | - | THE CENTRAL INDUSTRIAL SECURITY FORCE ACT, 1968 |
| the-central-provinces-court-of-war | pass | 12 | 5110 | 5110 | 4 (1169/1182/1149/1610) | 1.0 | - | THE CENTRAL PROVINCES COURT OF WARDS ACT, 1899 |
| the-central-provinces-financial-co | pass | 3 | 594 | 594 | 1 (594) | 1.0 | - | 2 THE CENTRAL PROVINCES FINANCIAL COMMISSIONER’S ACT, 1908 _ |
| the-central-provinces-land-revenue | pass | 39 | 18434 | 18434 | 16 (1104/915/1124/1187/1184/1141/1213/1191…) | 0.96 | chunk14_ends_mid_sentence | THE CENTRAL PROVINCES LAND-REVENUE ACT, 1881 |
| the-central-provinces-tenancy-act- | pass | 30 | 17018 | 17018 | 14 (1137/1237/1313/1236/1365/1174/1145/1154…) | 1.0 | chunk0_ends_mid_sentence, chunk13_ends_mid_sentence | THE CENTRAL PROVINCES TENANCY ACT, 1898 |
| the-central-reserve-police-force-a | pass | 8 | 3950 | 3950 | 3 (1382/1238/1330) | 1.0 | chunk2_ends_mid_sentence | THE CENTRAL RESERVE POLICE FORCE ACT, 1949 |
| the-central-road-and-infrastructur | pass | 12 | 3960 | 3670 | 3 (1190/1100/1378) | 1.0 | - | The Central Road and Infrastructure Fund Act, 2000 |
| the-central-sales-tax-act-1956.en. | pass | 24 | 13433 | 13433 | 11 (1327/1117/1102/1332/1156/1386/1343/1199…) | 1.0 | chunk0_ends_mid_sentence, chunk3_ends_mid_sentence, chunk4_ends_mid_sentence | THE CENTRAL SALES TAX ACT, 1956 |
| the-central-sales-tax-amendment-ac | pass | 14 | 5310 | 5024 | 5 (948/1020/945/1485/557) | 0.89 | missing_sections?, chunk4_ends_mid_sentence | THE CENTRAL SALES TAX (AMENDMENT) ACT, 1972 |
| the-central-sanskrit-universities- | pass | 38 | 17843 | 17764 | 16 (1132/822/1186/1112/1268/1140/1004/890…) | 1.0 | chunk13_ends_mid_sentence, chunk14_ends_mid_sentence | THE CENTRAL SANSKRIT UNIVERSITIES ACT, 2020 |
| the-central-silk-board-act-1948.en | pass | 13 | 6795 | 6795 | 6 (1109/1128/1105/1410/1108/929) | 1.0 | chunk2_ends_mid_sentence | THE CENTRAL SILK BOARD ACT, 1948 |
| the-central-universities-act-2009. | pass | 34 | 18611 | 18611 | 16 (1406/1334/1302/1218/1323/1251/1229/1124…) | 1.0 | - | THE CENTRAL UNIVERSITIES ACT, 2009 |
| the-central-vigilance-commission-a | pass | 14 | 6651 | 6651 | 6 (1175/1020/1234/1135/1111/976) | 1.0 | chunk1_ends_mid_sentence | THE CENTRAL VIGILANCE COMMISSION ACT, 2003 |
| the-cess-and-other-taxes-on-minera | pass | 6 | 806 | 806 | 1 (806) | 1.0 | - | 1 The Cess and Other Taxes on Minerals (Validation) Act, 199 |
| the-charitable-and-religious-trust | pass | 4 | 2408 | 2408 | 2 (1331/1076) | 1.0 | - | THE CHARITABLE AND RELIGIOUS TRUSTS ACT, 1920 |
| the-charitable-endowments-act-1890 | pass | 6 | 3253 | 3253 | 3 (1311/1249/693) | 1.0 | chunk0_ends_mid_sentence | THE CHARITABLE ENDOWMENTS ACT, 1890 |
| the-chartered-accountants-act-1949 | pass | 30 | 14864 | 14864 | 13 (1336/1227/1202/1241/1153/1215/1228/1104…) | 1.0 | chunk0_ends_mid_sentence, chunk8_ends_mid_sentence, chunk11_ends_mid_sentence | THE CHARTERED ACCOUNTANTS ACT, 1949 |
| the-chemical-weapons-convention-ac | review | 116 | 61365 | 60737 | 52 (1344/1112/1311/1289/1161/1175/1168/1366…) | 1.0 | review, chunk12_ends_mid_sentence, chunk17_ends_mid_sentence, chunk19_ends_mid_sentence, chunk20_ends_mid_sentence, chunk24_ends_mid_sentence, chunk30_ends_mid_sentence, chunk40_ends_mid_sentence, chunk44_ends_mid_sentence, chunk45_ends_mid_sentence | THE CHEMICAL WEAPONS CONVENTION ACT, 2000 |
| the-child-and-adolescent-labour-pr | pass | 11 | 4895 | 4895 | 4 (1197/1107/1163/1427) | 1.0 | - | THE CHILD AND ADOLESCENT (PROHIBITION AND REGULATION) ACT, 1 |
| the-child-labour-prohibition-and-r | pass | 12 | 5202 | 4935 | 4 (1248/1146/1105/1433) | 1.0 | - | THE CHILD LABOUR (PROHIBITION AND REGULATION) ACT, 1986 |
| the-chit-funds-act-1982.en.pdf | pass | 32 | 17743 | 16879 | 14 (1107/1105/1356/1125/1441/1192/1396/1149…) | 1.0 | chunk0_ends_mid_sentence, chunk1_ends_mid_sentence, chunk13_ends_mid_sentence | THE CHIT FUNDS ACT, 1982 |
| the-cigarettes-and-other-tobacco-p | pass | 12 | 5354 | 5249 | 5 (1048/1094/1099/1075/932) | - | chunk1_mid_section_start, chunk2_mid_section_start, chunk3_mid_section_start, chunk4_mid_section_start, chunk4_ends_mid_sentence | Cigarettes and Other Tobacco Products (Prohibition of Advert |
| the-cigarettes-and-other-tobacco-p | pass | 17 | 7003 | 7003 | 6 (808/1109/1136/1103/1112/1735) | 1.0 | chunk0_ends_mid_sentence | THE CIGARETTES AND OTHER TOBACCO PRODUCTS (PROHIBITION OFADV |
| the-cinematograph-act-1952.en.pdf | pass | 17 | 7240 | 7240 | 6 (1233/1192/1172/1169/1101/1373) | 1.0 | chunk2_ends_mid_sentence | The Cinematography Act, 1952 |
| the-civil-defence-act-1968.en.pdf | pass | 11 | 4605 | 4479 | 4 (729/1138/1108/1504) | 1.0 | - | The Civil Defence Act, 1968 |
| the-civil-liability-for-nuclear-da | pass | 16 | 7599 | 7599 | 7 (734/988/1134/1149/1075/1268/1248) | 1.0 | - | THE CIVIL LIABILITY FOR NUCLEAR DAMAGE ACT, 2010 |
| the-clinical-establishments-regist | pass | 22 | 9322 | 9240 | 8 (1375/1297/1169/1111/1342/1121/1078/745) | 1.0 | - | 1 The Clinical Establishments (Registration and Regulation)  |
| the-co-operative-societies-act-191 | pass | 13 | 6895 | 6895 | 6 (1160/1143/1112/1129/1283/1068) | 1.0 | chunk1_ends_mid_sentence, chunk4_ends_mid_sentence | THE CO-OPERATIVE SOCIETIES ACT, 1912 |
| the-coal-bearing-areas-acquisition | pass | 14 | 7261 | 7124 | 6 (1121/1107/1388/1277/1176/1055) | 1.0 | chunk2_ends_mid_sentence, chunk5_ends_mid_sentence | 1 The Coal Bearing Areas (Acquisition and Development) Act,  |
| the-coal-india-regulation-of-trans | pass | 6 | 1291 | 1291 | 1 (1291) | 1.0 | - | THE COAL INDIA (REGULATION OF TRANSFERS AND VALIDATION) ACT, |
| the-coal-mines-labour-welfare-fund | pass | 3 | 1019 | 1019 | 1 (1019) | 1.0 | - | THE COAL MINES LABOUR WELFARE FUND (REPEAL) ACT, 1986 |
| the-coal-mines-provident-fund-and- | pass | 17 | 9075 | 9075 | 7 (1279/1375/1201/1395/1118/1169/1538) | 1.0 | - | MISCELLANEOUS PROVISIONS ACT, 1948 |
| the-coal-mines-special-provisions- | pass | 30 | 12770 | 9785 | 9 (667/1272/1279/1273/1128/1181/1311/1074…) | 1.0 | chunk2_ends_mid_sentence, chunk5_ends_mid_sentence, chunk8_ends_mid_sentence | THE COAL MINES (SPECIAL PROVISIONS) ACT, 2015 |
| the-coast-guard-act-1978.en.pdf | pass | 31 | 17510 | 17510 | 14 (1395/1253/1165/1193/1272/1277/1127/1182…) | 1.0 | chunk0_ends_mid_sentence | THE COAST GUARD ACT, 1978 |
| the-coastal-shipping-act-2025.en.p | pass | 16 | 7464 | 7464 | 6 (1110/1321/1153/1117/1159/1604) | 1.0 | - | The Coastal Shipping Act, 2025 |
| the-coconut-development-board-act- | pass | 10 | 5101 | 5101 | 4 (1341/1104/1139/1515) | 1.0 | chunk1_ends_mid_sentence | THE COCONUT DEVELOPMENT BOARD ACT, 1979 |
| the-code-of-civil-procedure-1908.e | review | 347 | 191640 | 191541 | 165 (1103/1116/1103/1103/1103/1100/1102/883…) | - | review, chunk0_ends_mid_sentence, chunk5_ends_mid_sentence, chunk22_ends_mid_sentence, chunk25_ends_mid_sentence, chunk26_ends_mid_sentence, chunk27_ends_mid_sentence, chunk30_mid_section_start, chunk34_ends_mid_sentence, chunk37_ends_mid_sentence, chunk39_ends_mid_sentence, chunk52_ends_mid_sentence, chunk55_ends_mid_sentence, chunk58_ends_mid_sentence, chunk63_ends_mid_sentence, chunk79_ends_mid_sentence, chunk87_ends_mid_sentence, chunk101_ends_mid_sentence, chunk104_ends_mid_sentence, chunk110_ends_mid_sentence, chunk121_ends_mid_sentence, chunk123_ends_mid_sentence, chunk124_ends_mid_sentence, chunk125_ends_mid_sentence, chunk127_ends_mid_sentence, chunk133_mid_section_start, chunk134_ends_mid_sentence, chunk139_ends_mid_sentence, chunk146_ends_mid_sentence, chunk149_ends_mid_sentence, chunk153_mid_section_start, chunk159_ends_mid_sentence, chunk161_mid_section_start, chunk163_ends_mid_sentence | 1 The Code of Civil Procedure, 1908 ( ACT NO. 5 OF 1908 |
| the-code-of-comunidades-of-1961.en | review | 220 | 105040 | 103838 | 92 (1109/904/1075/1495/692/965/1072/1099…) | - | review, chunk0_ends_mid_sentence, chunk1_ends_mid_sentence, chunk3_mid_section_start, chunk4_mid_section_start, chunk5_ends_mid_sentence, chunk7_mid_section_start, chunk8_mid_section_start, chunk9_oversize, chunk10_ends_mid_sentence, chunk11_ends_mid_sentence, chunk13_mid_section_start, chunk18_mid_section_start, chunk20_ends_mid_sentence, chunk22_mid_section_start, chunk24_mid_section_start, chunk26_mid_section_start, chunk27_mid_section_start, chunk29_mid_section_start, chunk31_mid_section_start, chunk33_mid_section_start, chunk33_ends_mid_sentence, chunk39_mid_section_start, chunk40_mid_section_start, chunk44_ends_mid_sentence, chunk46_mid_section_start, chunk54_mid_section_start, chunk56_mid_section_start, chunk58_mid_section_start, chunk59_mid_section_start, chunk60_ends_mid_sentence, chunk62_ends_mid_sentence, chunk66_ends_mid_sentence, chunk68_mid_section_start, chunk68_ends_mid_sentence, chunk72_mid_section_start, chunk73_mid_section_start, chunk74_mid_section_start, chunk74_ends_mid_sentence, chunk77_mid_section_start, chunk78_mid_section_start, chunk79_mid_section_start, chunk80_mid_section_start, chunk81_mid_section_start, chunk82_mid_section_start, chunk83_mid_section_start, chunk84_mid_section_start, chunk85_ends_mid_sentence, chunk87_ends_mid_sentence, chunk88_ends_mid_sentence | The Goa Legislative Diploma No. 2070 dated 15-4-1961 (Amendm |
| the-code-of-criminal-procedure-197 | review | 368 | 120262 | 120262 | 102 (1042/1185/1290/1089/1138/1375/1102/1224…) | - | review, chunk5_ends_mid_sentence, chunk6_ends_mid_sentence, chunk9_ends_mid_sentence, chunk11_ends_mid_sentence, chunk14_ends_mid_sentence, chunk22_ends_mid_sentence, chunk28_ends_mid_sentence, chunk34_ends_mid_sentence, chunk46_ends_mid_sentence, chunk47_ends_mid_sentence, chunk52_mid_section_start, chunk54_ends_mid_sentence, chunk56_ends_mid_sentence, chunk57_ends_mid_sentence, chunk60_ends_mid_sentence, chunk66_ends_mid_sentence, chunk67_ends_mid_sentence, chunk72_ends_mid_sentence, chunk79_mid_section_start, chunk79_ends_mid_sentence, chunk80_ends_mid_sentence, chunk83_mid_section_start, chunk83_ends_mid_sentence, chunk85_mid_section_start, chunk86_ends_mid_sentence, chunk89_mid_section_start, chunk90_mid_section_start, chunk91_mid_section_start, chunk92_mid_section_start, chunk93_mid_section_start, chunk94_mid_section_start, chunk95_mid_section_start, chunk96_mid_section_start, chunk97_mid_section_start, chunk98_mid_section_start, chunk99_ends_mid_sentence, chunk100_ends_mid_sentence, chunk101_ends_mid_sentence | THE CODE OF CRIMINAL PROCEDURE, 1973 ACT NO. 2 OF 1974 |
| the-code-of-criminal-procedure-ame | reject | 3 | 0 | 0 | 0 () | - | - | needs_ocr,too_short,no_legislative_structure,no_title |
| the-code-on-social-security-2020.e | review | 113 | 63975 | 63073 | 54 (1105/956/1004/1091/1083/714/1085/1091…) | 1.0 | review, chunk3_mid_section_start, chunk4_mid_section_start, chunk5_mid_section_start, chunk5_ends_mid_sentence, chunk7_mid_section_start, chunk7_ends_mid_sentence, chunk11_ends_mid_sentence, chunk35_ends_mid_sentence, chunk36_ends_mid_sentence, chunk40_mid_section_start, chunk45_ends_mid_sentence, chunk50_mid_section_start, chunk50_ends_mid_sentence | 1 The Code on Social Security, 2020 ( ACT NO. 36 OF 2020 |
| the-code-on-wages-2019.en.pdf | pass | 32 | 17356 | 17356 | 16 (715/1089/1104/1138/790/1168/667/1240…) | 1.0 | chunk2_mid_section_start, chunk6_ends_mid_sentence | 1 The Code on Wages, 2019 ( ACT NO. 29 OF 2019 |
| the-coffee-act-1942.en.pdf | pass | 16 | 7861 | 7861 | 7 (1169/1116/1161/1109/1107/1125/1065) | 1.0 | chunk0_ends_mid_sentence, chunk1_ends_mid_sentence | THE COFFEE ACT, 1942 |
| the-coinage-act-2011.en.pdf | pass | 9 | 3557 | 3557 | 3 (1114/1152/1289) | 1.0 | - | THE COINAGE ACT, 2011 |
| the-coir-industry-act-1953.en.pdf | pass | 13 | 5014 | 4887 | 4 (1128/1230/1144/1385) | 1.0 | - | The Coir Industry Act, 1952 |
| the-collection-of-statistics-act-2 | pass | 9 | 4071 | 4071 | 4 (1145/1235/1143/548) | 0.68 | missing_sections? | THE COLLECTION OF STATISTICS ACT, 2008 |
| the-commercial-courts-act-2015.en. | pass | 24 | 12165 | 12165 | 10 (1374/1297/1171/1180/1080/941/1221/1264…) | 1.0 | chunk1_ends_mid_sentence, chunk4_ends_mid_sentence | THE COMMERCIAL COURTS ACT, 2015 |
| the-commercial-documents-evidence- | pass | 6 | 1559 | 1559 | 1 (1559) | 1.0 | - | THE COMMERCIAL DOCUMENTS EVIDENCE ACT, 1939 |
| the-commission-for-air-quality-man | pass | 18 | 8079 | 8079 | 7 (1390/1317/1105/1347/1120/1176/620) | 1.0 | chunk3_mid_section_start | Capital Region and Adjoining Areas Act, 2021 |
| the-commission-of-sati-prevention- | pass | 10 | 4188 | 4109 | 4 (1195/1114/1219/581) | 1.0 | - | The Commission of Sati (Prevention) Act, 1987 |
| the-commissions-of-inquiry-act-195 | pass | 10 | 4192 | 4192 | 3 (1193/1373/1626) | 1.0 | chunk0_ends_mid_sentence | The Commission of Inquiry Act, 1952 |
| the-companies-act-1956-no-1-of-195 | review | 332 | 273554 | 271682 | 230 (1109/1104/1104/1108/1104/1113/1000/1046…) | - | review, chunk0_ends_mid_sentence, chunk1_ends_mid_sentence, chunk2_ends_mid_sentence, chunk3_ends_mid_sentence, chunk4_ends_mid_sentence, chunk5_ends_mid_sentence, chunk8_mid_section_start, chunk11_ends_mid_sentence, chunk18_ends_mid_sentence, chunk20_ends_mid_sentence, chunk21_ends_mid_sentence, chunk26_mid_section_start, chunk28_ends_mid_sentence, chunk38_ends_mid_sentence, chunk42_ends_mid_sentence, chunk48_ends_mid_sentence, chunk66_ends_mid_sentence, chunk75_ends_mid_sentence, chunk79_ends_mid_sentence, chunk87_ends_mid_sentence, chunk100_ends_mid_sentence, chunk110_ends_mid_sentence, chunk118_ends_mid_sentence, chunk122_mid_section_start, chunk138_mid_section_start, chunk152_ends_mid_sentence, chunk154_ends_mid_sentence, chunk156_ends_mid_sentence, chunk159_ends_mid_sentence, chunk169_ends_mid_sentence, chunk184_ends_mid_sentence, chunk185_ends_mid_sentence, chunk189_ends_mid_sentence, chunk196_ends_mid_sentence, chunk199_ends_mid_sentence, chunk203_ends_mid_sentence, chunk204_ends_mid_sentence, chunk206_ends_mid_sentence, chunk208_ends_mid_sentence, chunk217_ends_mid_sentence, chunk220_mid_section_start, chunk221_mid_section_start, chunk222_ends_mid_sentence, chunk226_ends_mid_sentence, chunk228_mid_section_start | COMPANIES ACT, 1956 |
| the-companies-act-2013.en.pdf | review | 370 | 206340 | 201522 | 168 (1104/1103/1104/1277/1062/1061/1084/1468…) | - | review, chunk3_ends_mid_sentence, chunk8_ends_mid_sentence, chunk13_ends_mid_sentence, chunk22_ends_mid_sentence, chunk34_ends_mid_sentence, chunk41_ends_mid_sentence, chunk44_ends_mid_sentence, chunk57_ends_mid_sentence, chunk73_ends_mid_sentence, chunk83_ends_mid_sentence, chunk91_ends_mid_sentence, chunk100_ends_mid_sentence, chunk105_ends_mid_sentence, chunk112_ends_mid_sentence, chunk116_ends_mid_sentence, chunk133_mid_section_start, chunk138_ends_mid_sentence, chunk139_ends_mid_sentence, chunk141_ends_mid_sentence, chunk142_ends_mid_sentence, chunk149_ends_mid_sentence, chunk150_ends_mid_sentence, chunk155_mid_section_start, chunk156_ends_mid_sentence, chunk157_ends_mid_sentence, chunk158_ends_mid_sentence, chunk159_ends_mid_sentence, chunk160_ends_mid_sentence, chunk161_ends_mid_sentence, chunk163_ends_mid_sentence, chunk165_ends_mid_sentence | THE COMPANIES ACT, 2013 |
| the-companies-donations-to-nationa | pass | 5 | 641 | 641 | 1 (641) | - | - | The Companies (Donations to National Funds) Act, 1951 |
| the-companies-profits-surtax-act-1 | pass | 21 | 12046 | 12046 | 10 (1323/1354/1335/1248/1241/1288/1280/1259…) | 1.0 | chunk1_ends_mid_sentence, chunk3_ends_mid_sentence, chunk5_ends_mid_sentence | THE COMPANIES (PROFITS) SURTAX ACT, 1964 |
| the-company-secretaries-act-1980.e | pass | 29 | 14790 | 14790 | 13 (1289/1117/1234/1108/1213/1176/1200/1130…) | 1.0 | chunk0_ends_mid_sentence, chunk5_ends_mid_sentence | THE COMPANY SECRETARIES ACT, 1980 |
| the-compliance-of-various-orders-1 | reject | 20 | 5188 | 2424 | 0 () | - | - | administrative_notice,no_title |
| the-conservation-of-foreign-exchan | pass | 9 | 4556 | 4556 | 4 (1135/1194/1203/1024) | 1.0 | chunk1_ends_mid_sentence | PREVENTION OF SMUGGLING ACTIVITIES ACT, 1974 |
| the-constitution-of-india.en.pdf | review | 402 | 135907 | 133665 | 113 (1111/1108/1100/1105/1254/1175/1245/1128…) | 1.0 | review, chunk1_ends_mid_sentence, chunk9_ends_mid_sentence, chunk12_ends_mid_sentence, chunk22_ends_mid_sentence, chunk29_ends_mid_sentence, chunk32_ends_mid_sentence, chunk36_ends_mid_sentence, chunk38_ends_mid_sentence, chunk41_ends_mid_sentence, chunk64_ends_mid_sentence, chunk70_ends_mid_sentence, chunk78_ends_mid_sentence, chunk79_ends_mid_sentence, chunk81_ends_mid_sentence, chunk92_ends_mid_sentence, chunk95_ends_mid_sentence, chunk108_ends_mid_sentence, chunk111_ends_mid_sentence | The Constitution (One Hundredth Amendment) Act, 2015 |
| the-consumer-protection-act-1986.e | pass | 24 | 13514 | 13514 | 11 (1226/1103/1153/1403/1083/1161/1199/1234…) | 1.0 | chunk6_ends_mid_sentence | THE CONSUMER PROTECTION ACT, 1986 |
| the-consumer-protection-act-2019.e | pass | 39 | 21774 | 21774 | 19 (984/1087/1041/1085/1141/1110/1333/1182…) | 1.0 | chunk2_mid_section_start, chunk3_mid_section_start, chunk4_mid_section_start, chunk17_ends_mid_sentence | THE CONSUMER PROTECTION ACT, 2019 |
| the-consumer-protection-act.en.pdf | pass | 14 | 7521 | 7521 | 6 (1156/1126/1243/1389/1142/1461) | 0.94 | chunk1_mid_section_start | CONSUMER PROTECTION ACT, 1986 |
| the-contempt-of-courts-act-1971.en | pass | 10 | 4219 | 4114 | 4 (1147/1088/1114/765) | 1.0 | - | The Contempt of Courts Act, 1971 |
| the-contingency-fund-of-india-act- | pass | 5 | 993 | 993 | 1 (993) | 1.0 | - | The Contingency Fund of India Act, 1950 |
| the-contract-labour-regulation-and | pass | 12 | 6111 | 5971 | 5 (1136/1208/1122/1274/1231) | 1.0 | chunk0_ends_mid_sentence, chunk3_ends_mid_sentence | THE CONTRACT LABOUR (REGULATION AND ABOLITION) ACT, 1970 |
| the-control-of-national-highways-a | pass | 17 | 9355 | 9355 | 8 (1108/1302/1401/1222/1145/1463/1010/704) | 1.0 | chunk1_ends_mid_sentence | THE CONTROL OF NATIONAL HIGHWAYS (LAND AND TRAFFIC) ACT, 200 |
| the-control-of-national-highways-l | pass | 15 | 8353 | 8353 | 7 (1236/1190/562/1122/1145/1463/1635) | 1.0 | - | THE CONTROL OF NATIONAL HIGHWAYS (LAND AND TRAFFIC) ACT, 200 |
| the-copyright-act-1957.en.pdf | pass | 50 | 27975 | 27975 | 23 (1111/1368/1156/1120/1406/1144/1188/1110…) | 1.0 | chunk0_ends_mid_sentence, chunk4_ends_mid_sentence, chunk8_ends_mid_sentence, chunk9_ends_mid_sentence, chunk10_ends_mid_sentence, chunk15_ends_mid_sentence, chunk16_ends_mid_sentence | The Copyright Act, 1957 |
| the-cost-accountants-act-1959.en.p | pass | 27 | 14837 | 14837 | 12 (1316/1274/1229/1386/1156/1225/1182/1193…) | 1.0 | chunk0_ends_mid_sentence, chunk3_ends_mid_sentence, chunk5_ends_mid_sentence | THE COST ACCOUNTANTS ACT, 1959 |
| the-credit-information-companies-r | pass | 20 | 10537 | 10537 | 9 (1238/1107/1038/1227/1102/1107/1379/1323…) | 1.0 | chunk2_ends_mid_sentence, chunk8_ends_mid_sentence | THE CREDIT INFORMATION COMPANIES (REGULATION) ACT, 2005 |
| the-criminal-law-amendment-act-193 | pass | 11 | 3838 | 3593 | 4 (1241/840/927/585) | 0.5 | missing_sections?, chunk1_ends_mid_sentence, chunk3_ends_mid_sentence | Criminal Law Amendment e$kttitle, 1 Act, 1932 |
| the-criminal-law-amendment-act-200 | review | 6 | 2411 | 2332 | 2 (1482/850) | 0.03 | missing_sections?, review, chunk0_ends_mid_sentence, chunk1_ends_mid_sentence | no_title |
| the-criminal-law-amendment-act-201 | pass | 16 | 7087 | 6826 | 6 (1104/1173/1108/1121/1381/918) | - | chunk4_ends_mid_sentence | THE CRIMINAL LAW (AMENDMENT) ACT, 2013 |
| the-criminal-law-amendment-act-201 | pass | 7 | 2808 | 2808 | 2 (1111/1697) | 1.0 | chunk1_ends_mid_sentence | THE CRIMINAL LAW (AMENDMENT) ACT, 2018 |
| the-customs-act-1962.en.pdf | review | 129 | 75467 | 75401 | 62 (1101/1107/1163/1005/1122/1138/1153/1193…) | 1.0 | review, chunk8_ends_mid_sentence, chunk12_ends_mid_sentence, chunk15_ends_mid_sentence, chunk21_ends_mid_sentence, chunk34_ends_mid_sentence, chunk35_ends_mid_sentence, chunk42_ends_mid_sentence, chunk46_ends_mid_sentence, chunk48_ends_mid_sentence, chunk52_ends_mid_sentence, chunk60_ends_mid_sentence | The Customs Act, 1962 |
| the-customs-tariff-act-1975.en.pdf | pass | 20 | 11059 | 11059 | 9 (1262/1274/1315/1247/1147/1094/1394/1277…) | 1.0 | chunk1_ends_mid_sentence, chunk3_ends_mid_sentence, chunk4_ends_mid_sentence | THE CUSTOMS TARIFF ACT, 1975 |
| the-cutchi-memons-act-1938.en.pdf | review | 2 | 284 | 284 | 1 (283) | - | short(<500), review | THE CUTCHI MEMONS ACT, 1938 |
| the-dakshina-bharat-hindi-prachar- | pass | 3 | 1141 | 1141 | 1 (1141) | 1.0 | - | THE DAKSHINA BHARAT HINDI PRACHAR SABHA ACT, 1964 |
| the-dalmia-dadri-cement-limited-ac | pass | 12 | 6309 | 6309 | 5 (1400/1195/1154/1126/1434) | 1.0 | - | THE DALMIA DADRI CEMENT LIMITED (ACQUISITION AND TRANSFER OF |
| the-dam-safety-act-2021.en.pdf | pass | 30 | 11361 | 11361 | 10 (855/1217/1121/1333/1303/1111/1146/1186…) | 1.0 | chunk0_ends_mid_sentence, chunk7_ends_mid_sentence | The Dam Safety Act, 2021 |
| the-damodar-valley-corporation-act | pass | 18 | 6646 | 6541 | 6 (1222/1131/1109/1129/1145/804) | 1.0 | chunk1_ends_mid_sentence | The Damodar Valley Corporation Act, 1948. |
| the-dangerous-machines-regulation- | pass | 12 | 6449 | 6449 | 5 (1450/1282/1173/1170/1374) | 1.0 | chunk2_ends_mid_sentence, chunk4_ends_mid_sentence | THE DANGEROUS MACHINES (REGULATION) ACT, 1983 |
| the-defence-of-india-1971.en.pdf | pass | 23 | 11823 | 11823 | 11 (1047/1089/1080/1174/1423/1102/1082/920…) | - | chunk2_mid_section_start, chunk3_mid_section_start, chunk3_ends_mid_sentence, chunk7_mid_section_start, chunk9_mid_section_start, chunk10_ends_mid_sentence | THE DEFENCE OF INDIA ACT, 1971 |
| the-dekkhan-agriculturists-relief- | pass | 10 | 3681 | 3598 | 3 (1134/1122/1342) | 1.0 | - | Registration Act, 1877. |
| the-delhi-development-act-1957.en. | pass | 29 | 16559 | 16559 | 13 (1429/1215/1192/1125/1284/1411/1286/1332…) | 1.0 | chunk5_ends_mid_sentence, chunk7_ends_mid_sentence | THE DELHI DEVELOPMENT ACT, 1957 |
| the-delhi-special-police-establish | pass | 5 | 2205 | 2205 | 2 (1110/1095) | 1.0 | - | THE DELHI SPECIAL POLICE ESTABLISHMENT ACT, 1946 |
| the-delimitation-act-2002.en.pdf | pass | 6 | 3258 | 3258 | 3 (1163/1135/960) | 1.0 | - | THE DELIMITATION ACT, 2002 |
| the-delivery-of-books-and-newspape | pass | 6 | 1403 | 1308 | 1 (1307) | 1.0 | - | THE DELIVERY OF BOOKS AND NEWSPAPERS (PUBLIC LIBRARIES) ACT, |
| the-dentists-act-1948.en.pdf | pass | 37 | 17638 | 15741 | 13 (1119/1228/1472/1396/1305/1219/1119/1200…) | 1.0 | chunk7_ends_mid_sentence | THE DENTISTS ACT, 1948 |
| the-departmental-inquiries-enforce | pass | 6 | 1458 | 1458 | 1 (1458) | 1.0 | - | The Departmental Inquiries (Enforcement of Attendance of Wit |
| the-departmentalisation-of-union-a | pass | 3 | 783 | 783 | 1 (783) | - | - | Accounts (Transfer of Personnel) Act, 1976. |
| the-deposit-insurance-and-credit-g | pass | 26 | 14664 | 14664 | 12 (1363/1387/1193/1247/1375/1459/1240/1206…) | 1.0 | chunk0_ends_mid_sentence, chunk3_ends_mid_sentence, chunk6_ends_mid_sentence | THE DEPOSIT INSURANCE AND CREDIT GUARANTEE CORPORATION ACT,  |
| the-depositories-act-1996.en.pdf | pass | 20 | 10022 | 10022 | 9 (1101/1131/1164/1181/1156/1190/1294/1161…) | 1.0 | chunk0_ends_mid_sentence | The Depositories Act, 1996 |
| the-designs-act-2000.en.pdf | pass | 18 | 9619 | 9619 | 9 (1282/1186/1149/1174/1135/1185/859/911…) | 1.0 | chunk3_ends_mid_sentence, chunk7_ends_mid_sentence, chunk8_ends_mid_sentence | The Designs Act, 2000 |
| the-destruction-of-records-act-191 | pass | 3 | 817 | 817 | 1 (817) | 0.19 | missing_sections? | THE DESTRUCTION OF RECORDS ACT, 1917 |
| the-destructive-insects-and-pests- | pass | 4 | 1839 | 1839 | 1 (1839) | 1.0 | chunk0_oversize | THE DESTRUCTIVE INSECTS AND PESTS ACT, 1914 |
| the-destructive-insects-and-pests- | pass | 6 | 1004 | 925 | 1 (925) | 1.0 | - | The Destructive Insects and Pests (Amendment and Validation) |
| the-digital-personal-data-protecti | pass | 21 | 10685 | 10685 | 9 (1205/1303/1347/1124/1222/1129/1223/1350…) | 1.0 | chunk8_ends_mid_sentence | THE DIGITAL PERSONAL DATA PROTECTION ACT, 2023 |
| the-diplomatic-and-consular-office | pass | 3 | 1128 | 1128 | 1 (1128) | 1.0 | - | THE DIPLOMATIC AND CONSULAR OFFICERS (OATHS AND FEES) ACT, 1 |
| the-diplomatic-relations-vienna-co | pass | 11 | 4255 | 4175 | 4 (1356/1133/1178/508) | 1.0 | chunk0_ends_mid_sentence | The Diplomatic Relations (Vienna Convention) Act, 1972 |
| the-direct-tax-vivad-se-vishwas-ac | pass | 9 | 4419 | 4419 | 3 (1488/1248/1682) | 1.0 | - | THE DIRECT TAX VIVAD SE VISHWAS ACT, 2020 |
| the-disaster-management-act-2005.e | pass | 39 | 18676 | 18574 | 16 (1187/1278/1406/1248/1215/1274/1190/1116…) | 1.0 | chunk0_ends_mid_sentence, chunk4_ends_mid_sentence, chunk9_ends_mid_sentence, chunk15_ends_mid_sentence | The Disaster Management Act, 2005 |
| the-dissolution-of-muslim-marriage | pass | 3 | 1070 | 1070 | 1 (1070) | 1.0 | - | THE DISSOLUTION OF MUSLIM MARRIAGES ACT, 1939 |
| the-dissolution-of-muslim-marriage | pass | 3 | 1070 | 1070 | 1 (1070) | 1.0 | - | THE DISSOLUTION OF MUSLIM MARRIAGES ACT, 1939 |
| the-disturbed-areas-special-courts | pass | 6 | 2484 | 2484 | 2 (1159/1325) | 1.0 | - | THE DISTURBED AREAS (SPECIAL COURTS) ACT, 1976 |
| the-dock-workers-regulation-of-emp | pass | 8 | 3457 | 3457 | 3 (1108/1182/1167) | 1.0 | - | THE DOCK WORKERS (REGULATION OF EMPLOYMENT) ACT, 1948 |
| the-dock-workers-regulation-of-emp | pass | 6 | 1036 | 1036 | 1 (1036) | - | - | THE DOCK WORKERS (REGULATION OF EMPLOYMENT) (INAPPLICABILITY |
| the-domestic-voilence-act.en.pdf | pass | 12 | 6169 | 6169 | 5 (1039/1334/1107/1145/1544) | 1.0 | chunk0_ends_mid_sentence | THE PROTECTION OF WOMEN FROM DOMESTIC VIOLENCE ACT, 2005 |
| the-dowry-prohibition-act-1961.en. | pass | 6 | 3133 | 3133 | 3 (1109/1319/705) | 1.0 | - | THE DOWRY PROHIBITION ACT, 1961 |
| the-dr-rajendra-prasad-central-agr | pass | 32 | 15784 | 15784 | 14 (1163/1240/1184/1152/1386/922/1235/999…) | 1.0 | chunk1_ends_mid_sentence | THE DR. RAJENDRA PRASAD CENTRAL AGRICULTURAL UNIVERSITY ACT, |
| the-drugs-and-cosmetics-act-1940.e | pass | 43 | 22447 | 21907 | 18 (1225/1112/1210/1302/1399/1195/1101/1251…) | 1.0 | chunk15_ends_mid_sentence | THE DRUGS AND COSMETICS ACT, 1940 |
| the-drugs-and-magic-remedies-objec | pass | 12 | 3143 | 2983 | 3 (1173/1149/661) | 0.48 | missing_sections? | The Drugs and Magic Remedies (Objectionable Advertisements)  |
| the-durgah-khawaja-saheb-act-1955. | pass | 8 | 3136 | 3043 | 3 (1166/1200/677) | 1.0 | - | The Durgah Khawaja Saheb Act, 1955 |
| the-economic-offences-inapplicabil | pass | 3 | 593 | 593 | 1 (593) | 1.0 | - | THE ECONOMIC OFFENCES (IN APPLICABILITY OF LIMITATION) ACT,  |
| the-electricity-regulatory-commiss | pass | 21 | 9996 | 9996 | 8 (1332/1454/1230/1129/1134/1207/1201/1309) | 1.0 | chunk1_ends_mid_sentence, chunk6_ends_mid_sentence, chunk7_ends_mid_sentence | Electricity Reform Act, 1997. |
| the-elephants-preservation-act-187 | review | 3 | 491 | 491 | 1 (491) | 0.5 | short(<500), missing_sections?, review | servation Act, 1879 |
| the-elephants-preservation-act-187 | review | 3 | 491 | 491 | 1 (491) | 0.5 | short(<500), missing_sections?, review | servation Act, 1879 |
| the-emblems-and-names-prevention-o | pass | 9 | 3058 | 2963 | 2 (1287/1676) | 1.0 | - | THE EMBLEMS AND NAMES (PREVENTION OF IMPROPER USE) ACT, 1950 |
| the-emigration-act-1983.en.pdf | pass | 16 | 8816 | 8816 | 7 (1241/1305/1140/1314/1149/1133/1532) | 1.0 | - | THE EMIGRATION ACT, 1983 |
| the-employee-s-compensation-act-19 | pass | 41 | 20118 | 19099 | 16 (1266/1166/1147/1145/1400/1231/1227/1484…) | 1.0 | chunk1_ends_mid_sentence, chunk3_ends_mid_sentence, chunk7_ends_mid_sentence, chunk13_ends_mid_sentence | PENSATION AMOUNT IN CASE OF PERMANENT DISABLEMENT AND DEATH. |
| the-employee-s-compensation-act-19 | pass | 41 | 20118 | 19099 | 16 (1266/1166/1147/1145/1400/1231/1227/1484…) | 1.0 | chunk1_ends_mid_sentence, chunk3_ends_mid_sentence, chunk7_ends_mid_sentence, chunk13_ends_mid_sentence | PENSATION AMOUNT IN CASE OF PERMANENT DISABLEMENT AND DEATH. |
| the-employees-compensation-amendme | pass | 2 | 561 | 561 | 1 (561) | 1.0 | - | THE EMPLOYEE'S COMPENSATION (AMENDMENT) ACT, 2017 |
| the-employees-provident-funds-and- | pass | 46 | 23579 | 22233 | 19 (1118/1102/1194/1139/1366/1198/1169/1270…) | 1.0 | chunk2_ends_mid_sentence, chunk11_ends_mid_sentence, chunk16_ends_mid_sentence | Provisions Act, 1952 |
| the-employment-exchanges-compulsor | pass | 6 | 1986 | 1986 | 1 (1963) | 0.8 | missing_sections?, chunk0_oversize | THE EMPLOYMENT EXCHANGES (COMPULSORY NOTIFICATION OF VACANCI |
| the-employment-of-manual-scavenger | pass | 11 | 4790 | 4790 | 4 (1142/1114/1112/1421) | 1.0 | - | Dry Latrines (Prohibition) Act, 1993 |
| the-enemy-property-act-1968.en.pdf | pass | 11 | 6672 | 6672 | 6 (1107/1272/1345/1291/1114/543) | 1.0 | chunk1_ends_mid_sentence | THE ENEMY PROPERTY ACT, 1968 |
| the-energy-conservation-act-2001.e | pass | 24 | 13100 | 13100 | 11 (1499/1159/1201/1480/1104/1103/1156/1153…) | 1.0 | chunk0_ends_mid_sentence, chunk3_ends_mid_sentence | THE ENERGY CONSERVATION ACT, 2001 |
| the-english-and-foreign-languages- | pass | 29 | 15508 | 15508 | 13 (1284/1467/1116/1137/1120/982/1231/1349…) | 1.0 | - | THE ENGLISH AND FOREIGN LANGUAGES UNIVERSITY ACT, 2006 |
| the-environment-protection-act-198 | pass | 15 | 5435 | 5435 | 5 (1166/1160/1163/1135/810) | 0.96 | chunk0_ends_mid_sentence, chunk4_ends_mid_sentence | The Environment (Protection) Act, 1986 |
| the-environment-protection-act-198 | pass | 13 | 6066 | 6066 | 5 (1329/1122/1213/1117/1283) | 1.0 | - | THE ENVIRONMENT (PROTECTION) ACT, 1986 |
| the-epidemic-diseases-act-1897.en. | pass | 5 | 2058 | 2058 | 2 (1102/956) | 1.0 | chunk1_ends_mid_sentence | THE EPIDEMIC DISEASES ACT, 1897 |
| the-equal-remuneration-act-1976.en | pass | 8 | 3350 | 3350 | 3 (1207/1325/770) | 0.83 | missing_sections?, chunk2_ends_mid_sentence | THE EQUAL REMUNERATION-ACT, 1976 |
| the-essential-commodities-act-1955 | pass | 26 | 13689 | 13689 | 11 (1388/1204/1316/1446/841/1088/1180/1332…) | 1.0 | chunk2_ends_mid_sentence, chunk6_mid_section_start, chunk7_ends_mid_sentence, chunk10_ends_mid_sentence | The Essential Commodities Act, 1955 |
| the-essential-commodities-special- | pass | 3 | 2244 | 2244 | 2 (1033/1210) | 1.0 | - | The Essential Commodities (Special Provisions) Act, 1981 |
| the-expenditure-tax-act-1987.en.pd | pass | 12 | 7208 | 7208 | 6 (1107/1159/1101/1112/1315/1411) | 1.0 | - | THE EXPENDITURE-TAX ACT, 1987 |
| the-explosive-substances-act-1908. | pass | 3 | 1075 | 1075 | 1 (1075) | 1.0 | - | THE EXPLOSIVE SUBSTANCES ACT, 1908 |
| the-explosives-act-1884.en.pdf | pass | 12 | 6603 | 6603 | 5 (1303/1234/1142/1281/1641) | 1.0 | chunk0_ends_mid_sentence | THE EXPLOSIVES ACT, 1884 |
| the-export-import-bank-of-india-ac | pass | 15 | 7496 | 7496 | 6 (1203/1125/1130/1100/1225/1713) | 1.0 | - | THE EXPORT-IMPORT BANK OF INDIA ACT, 1981 |
| the-export-quality-control-and-ins | pass | 12 | 7058 | 7058 | 6 (1173/1290/1134/1230/1159/1071) | 1.0 | - | THE EXPORT (QUALITY CONTROL AND INSPECTION) ACT, 1963 |
| the-extracts-from-representation-o | review | 2 | 887 | 887 | 1 (887) | - | review | Extracts from Representation of the People Act, 1950 |
| the-extradition-act-1962.en.pdf | pass | 12 | 5934 | 5934 | 5 (1137/1109/1229/1232/1226) | 1.0 | chunk1_ends_mid_sentence | THE EXTRADITION ACT, 1962 |
| the-factories-act-central-act.en.p | pass | 60 | 34651 | 31042 | 26 (1318/1218/1333/1322/1192/1241/1119/1169…) | 1.0 | chunk9_ends_mid_sentence, chunk11_ends_mid_sentence | THE FACTORIES ACT, 1948 |
| the-factoring-regulation-act-2011. | pass | 13 | 6841 | 6841 | 6 (1346/1157/1168/1165/1121/884) | 1.0 | - | THE FACTORING REGULATION ACT, 2011 |
| the-factory-act-1948.en.pdf | pass | 68 | 33314 | 31424 | 27 (1511/1034/1410/1343/1276/1079/1105/688…) | 0.94 | chunk0_ends_mid_sentence, chunk5_ends_mid_sentence, chunk7_ends_mid_sentence, chunk22_ends_mid_sentence | The Factories Act, 1948 |
| the-family-courts-act-1984.en.pdf | pass | 8 | 4016 | 4016 | 3 (1387/1136/1493) | 1.0 | - | THE FAMILY COURTS ACT, 1984 |
| the-faridabad-development-corporat | pass | 8 | 3559 | 3559 | 3 (1137/1103/1319) | 1.0 | - | THE FARIDABAD DEVELOPMENT CORPORATION ACT, 1956 |
| the-farm-laws-repeal-act-2021.en.p | pass | 6 | 1105 | 1105 | 1 (1105) | 1.0 | - | The Farm Laws Repeal Act, 2021 |
| the-finance-commission-miscellaneo | pass | 3 | 972 | 972 | 1 (972) | 1.0 | - | THE FINANCE COMMISSION (MISCELLANEOUS PROVISIONS) ACT, 1951 |
| the-fiscal-responsibility-and-budg | pass | 7 | 2986 | 2986 | 3 (1108/1100/777) | 1.0 | - | THE FISCAL RESPONSIBILITY AND BUDGET MANAGEMENT ACT, 2003 |
| the-food-corporations-act-1964.en. | pass | 18 | 9202 | 9202 | 8 (1224/1349/1130/1102/1180/1252/1276/685) | 0.98 | chunk1_ends_mid_sentence, chunk7_ends_mid_sentence | THE FOOD CORPORATIONS ACT, 1964 |
| the-food-safety-and-standards-act- | pass | 45 | 24272 | 24168 | 20 (1117/1100/621/1359/1165/908/1105/1080…) | 1.0 | chunk2_mid_section_start, chunk2_ends_mid_sentence, chunk8_ends_mid_sentence | THE FOOD SAFETY AND STANDARDS ACT, 2006 |
| the-footwear-design-and-developmen | pass | 12 | 6299 | 6077 | 5 (1230/1178/1212/1131/1326) | 1.0 | chunk2_ends_mid_sentence | THE FOOTWEAR DESIGN AND DEVELOPMENT INSTITUTE ACT, 2017 |
| the-foreign-aircraft-exemption-fro | review | 2 | 376 | 376 | 1 (376) | - | short(<500), review | THE FOREIGN AIRCRAFT (EXEMPTION FROM TAXES AND DUTIES ON FUE |
| the-foreign-contribution-regulatio | pass | 13 | 6772 | 6772 | 6 (796/1225/1283/1361/1132/975) | 1.0 | chunk5_ends_mid_sentence | THE FOREIGN CONTRIBUTION (REGULATION) ACT, 1976 |
| the-foreign-contribution-regulatio | pass | 25 | 12130 | 12130 | 11 (697/1152/1165/1281/1390/1175/1250/1153…) | 1.0 | chunk1_ends_mid_sentence | THE FOREIGN CONTRIBUTION (REGULATION) ACT, 2010 |
| the-foreign-exchange-management-ac | pass | 24 | 11904 | 11796 | 10 (845/1316/1495/912/1121/1276/1178/1144…) | 1.0 | - | The Foreign Exchange Management Act, 1999 |
| the-foreign-trade-development-and- | pass | 17 | 7268 | 7186 | 6 (1101/1302/1257/1135/1201/1190) | 1.0 | chunk2_ends_mid_sentence | The Foreign Trade (Development and Regulation) Act, 1992 |
| the-foreigners-act-1946.en.pdf | reject | 8 | 0 | 0 | 0 () | - | - | needs_ocr,too_short,no_legislative_structure,no_title |
| the-foreigners-law-application-and | review | 2 | 325 | 325 | 1 (325) | - | short(<500), review | THE FOREIGNERS LAW (APPLICATION AND AMENDMENT) ACT, 1962 |
| the-forest-conservation-act-1980.e | reject | 2 | 684 | 0 | 0 () | - | - | THE FOREST (CONSERVATION) ACT, 1980 |
| the-former-secretary-of-state-serv | pass | 10 | 3577 | 3331 | 3 (1226/1174/931) | 1.0 | - | The Former Secretary of State Service Officers (Conditions o |
| the-forward-contracts-regulation-a | pass | 25 | 13100 | 12974 | 11 (978/1110/1335/1292/1325/1252/1215/1219…) | 1.0 | chunk2_ends_mid_sentence, chunk5_ends_mid_sentence | The Forward Contracts (Regulation) Act, 1952 |
| the-fruit-belt-adhiniyam-1993.en.p | reject | 3 | 9 | 9 | 0 () | - | - | needs_ocr,too_short,no_legislative_structure,no_title |
| the-fugitive-economic-offenders-ac | pass | 13 | 5778 | 5778 | 5 (1328/1148/1122/1163/1017) | 1.0 | - | THE FUGITIVE ECONOMIC OFFENDERS ACT, 2018 |
| the-gajapathinagaram-taluk-and-pra | pass | 37 | 5057 | 1872 | 1 (1871) | 0.3 | missing_sections?, chunk0_oversize | Gajapathinagaram Taluk and 1[Prakasam] District (Formation)  |
| the-gangasagar-mela-act-1953.en.pd | review | 1 | 377 | 377 | 1 (377) | - | short(<500), review | THE CANCASACAR MELA ACT, 1953. |
| the-general-clauses-act-1897.en.pd | pass | 17 | 7595 | 7595 | 7 (1069/557/1133/1101/1128/1272/1331) | 1.0 | - | The General Clauses Act, 1897 |
| the-general-instruction-for-revisi | reject | 78 | 4142 | 1368 | 0 () | - | - | no_legislative_structure,no_title |
| the-general-insurance-business-nat | pass | 24 | 11181 | 9833 | 8 (1163/1485/1151/1408/1125/1123/1102/1275) | 1.0 | chunk7_ends_mid_sentence | 1 The General Insurance Business (Nationalisation) Act, 1972 |
| the-general-sales-tax-validation-a | pass | 3 | 1302 | 1302 | 1 (1300) | 0.14 | missing_sections? | THE GENERAL SALES TAX (VALIDATION) ACT, 1964 |
| the-geneva-conventions-act-1960.en | pass | 108 | 59645 | 59645 | 53 (1372/1293/846/1445/1388/552/1237/696…) | 1.0 | chunk2_ends_mid_sentence, chunk9_ends_mid_sentence, chunk15_ends_mid_sentence, chunk17_mid_section_start, chunk22_mid_section_start, chunk23_mid_section_start, chunk24_mid_section_start, chunk25_mid_section_start, chunk27_mid_section_start, chunk28_mid_section_start, chunk30_mid_section_start, chunk33_mid_section_start, chunk34_mid_section_start, chunk36_mid_section_start, chunk38_mid_section_start, chunk39_mid_section_start, chunk40_mid_section_start, chunk41_mid_section_start, chunk42_mid_section_start, chunk45_ends_mid_sentence, chunk47_mid_section_start, chunk50_ends_mid_sentence, chunk52_mid_section_start | THE GENEVA CONVENTIONS ACT, 1960 |
| the-geographical-indications-of-go | pass | 31 | 17093 | 17000 | 14 (1187/1248/1442/1204/1180/1263/1266/1188…) | 1.0 | chunk0_ends_mid_sentence | The Geographical Indications of Goods (Registration and Prot |
| the-gold-bonds-immunities-and-exem | pass | 6 | 1234 | 1234 | 1 (1234) | 1.0 | - | The Gold Bonds (Immunities and Exemptions) Act, 1993 |
| the-good-prisoner-act.en.pdf | pass | 5 | 1579 | 1579 | 1 (1577) | 0.82 | missing_sections? | RELEASE ACT 1962 |
| the-goods-and-services-tax-compens | pass | 13 | 5849 | 5721 | 5 (831/860/1157/1267/1605) | 1.0 | chunk1_ends_mid_sentence, chunk2_ends_mid_sentence | 1 The Goods and Services Tax (Compensation to States) Act, 2 |
| the-government-buildings-act-1899. | pass | 3 | 734 | 734 | 1 (733) | 1.0 | - | THE GOVERNMENT BUILDINGS ACT, 1899 |
| the-government-of-union-territorie | pass | 37 | 16581 | 16581 | 14 (1259/1132/1113/1114/1374/1195/1224/1145…) | 1.0 | chunk0_ends_mid_sentence, chunk9_ends_mid_sentence, chunk13_ends_mid_sentence | The Government of Union Territories Act, 1963 |
| the-government-securities-act-2006 | pass | 12 | 7476 | 7476 | 7 (1237/910/1225/1117/1189/1119/679) | 1.0 | - | THE GOVERNMENT SECURITIES ACT, 2006 |
| the-governors-emoluments-allowance | pass | 7 | 2122 | 1992 | 1 (1991) | 1.0 | chunk0_oversize | The Governors (Emoluments, Allowances and Privileges) Act, 1 |
| the-gram-nyayalayas-act-2008.en.pd | pass | 12 | 5668 | 5668 | 5 (1139/1130/1117/1162/1119) | 1.0 | - | THE GRAM NYAYALAYAS ACT, 2008 |
| the-guardians-and-wards-act-1890.e | pass | 17 | 8458 | 8458 | 7 (1488/1183/1166/1221/1330/1181/889) | 1.0 | chunk1_ends_mid_sentence, chunk6_ends_mid_sentence | THE GUARDIANS AND WARDS ACT, 1890 |
| the-guruvayoor-devaswom-act-1971-n | review | 19 | 5588 | 4533 | 4 (1250/1258/1091/877) | 0.16 | missing_sections?, review, chunk2_ends_mid_sentence, chunk3_ends_mid_sentence | called the Guruvayoor Devaswom Act, 1971 |
| the-haj-committee-act-2002.en.pdf | pass | 16 | 7824 | 7824 | 7 (1129/1198/1130/1214/1144/1122/887) | 1.0 | - | THE HAJ COMMITTEE ACT, 2002 |
| the-handlooms-reservation-of-artic | pass | 9 | 3508 | 3427 | 3 (1200/1146/1081) | 1.0 | - | 1 The Handlooms (Reservation of Articles for Production) Act |
| the-health-security-se-national-se | pass | 26 | 12888 | 12888 | 10 (1281/1259/1243/1518/1117/1403/1271/1109…) | 1.0 | chunk0_ends_mid_sentence | Cess Act, 2025 |
| the-high-court-at-patna-establishm | review | 2 | 241 | 241 | 1 (241) | - | short(<500), review | THE HIGH COURT AT PATNA (ESTABLISHMENT OF A PERMANENT BENCH  |
| the-high-court-judges-salaries-and | pass | 18 | 7682 | 7507 | 7 (1187/1329/946/1184/1177/1102/582) | 1.0 | chunk2_ends_mid_sentence | 1 The High Court Judge (Salaries and Conditions of Service)  |
| the-high-courts-seals-act-1950.en. | review | 5 | 448 | 448 | 1 (448) | - | short(<500), review | The High Courts (Seals) Act, 1950 |
| the-hind-cycles-limited-and-sen-ra | pass | 16 | 7256 | 7191 | 6 (909/1290/1348/1025/1320/1299) | 1.0 | chunk5_ends_mid_sentence | Sen-Raleigh Limited (Nationalisation) Act, 1980. |
| the-hindi-sahitya-sammelan-act-196 | pass | 6 | 2995 | 2995 | 3 (1192/1228/575) | 1.0 | chunk1_ends_mid_sentence | THE HINDI SAHITYA SAMMELAN ACT, 1962 |
| the-hindi-sahitya-sammelan-reorgan | pass | 8 | 2738 | 2738 | 2 (1392/1344) | 1.0 | - | Sammelan registered under the Societies Registration Act, 18 |
| the-hindu-adoptions-and-maintenanc | pass | 9 | 4473 | 4473 | 4 (1074/1255/1137/1006) | 1.0 | - | THE HINDU ADOPTIONS AND MAINTENANCE ACT, 1956 |
| the-hindu-disposition-of-property- | pass | 2 | 560 | 560 | 1 (560) | 1.0 | - | THE HINDU DISPOSITION OF PROPERTY ACT, 1916 |
| the-hindu-gains-of-learning-act-19 | pass | 3 | 634 | 634 | 1 (634) | - | - | THE HINDU GAINS OF LEARNING ACT, 1930 |
| the-hindu-marriage-act-1955.en.pdf | pass | 17 | 8091 | 7949 | 6 (1225/1394/1184/1290/1411/1445) | 1.0 | - | The Hindu Marriage Act, 1955 |
| the-hindu-minority-and-guardianshi | pass | 4 | 1972 | 1972 | 1 (1971) | 1.0 | chunk0_oversize | THE HINDU MINORITY AND GUARDIANSHIP ACT, 1956 |
| the-hindu-succession-act-1956.en.p | pass | 15 | 7103 | 6892 | 6 (1316/1345/1113/1126/846/1143) | 1.0 | chunk4_ends_mid_sentence, chunk5_ends_mid_sentence | THE HINDU SUCCESSION ACT, 1956 |
| the-homoeopathy-central-council-ac | pass | 62 | 19559 | 11236 | 9 (1308/1160/1494/1165/1102/1220/1202/1287…) | 0.97 | chunk6_ends_mid_sentence, chunk7_ends_mid_sentence | THE HOMOEOPATHY CENTRAL COUNCIL ACT, 1973 |
| the-human-immunodeficiency-virus-a | pass | 16 | 8030 | 8030 | 7 (797/1096/1274/1127/1222/1113/1400) | 1.0 | chunk2_mid_section_start | IMMUNE DEFICIENCY SYNDROME (PREVENTION AND CONTROL) ACT, 201 |
| the-human-organ-transplantation-ac | review | 19 | 10849 | 8813 | 7 (1365/1195/1483/1116/1136/1128/1390) | 1.0 | review | H u m a n O rg a n s a n d T issu e s Act, 1994 |
| the-human-transplant-act-1994.en.p | pass | 16 | 8741 | 8741 | 7 (1347/1190/1467/1101/1104/1150/1382) | 1.0 | chunk3_ends_mid_sentence | THE TRANSPLANTATION OF HUMAN ORGANS AND TISSUES ACT, 1994 |
| the-illegal-migrants-determination | pass | 11 | 5523 | 5439 | 5 (1228/1363/1104/1204/540) | 1.0 | - | THE ILLEGAL MIGRANTS (DETERMINATION BY TRIBUNALS) ACT, 1983 |
| the-immigration-and-foreigners-act | pass | 16 | 7689 | 7689 | 6 (1463/1267/1466/1368/1287/838) | 1.0 | - | The Immigration and Foreigners Act, 2025 |
| the-immoral-traffic-prevention-act | pass | 18 | 11020 | 11020 | 10 (1379/1201/1118/1131/1182/1005/1302/949…) | 1.0 | chunk0_ends_mid_sentence | THE IMMORAL TRAFFIC (PREVENTION) ACT, 1956 |
| the-inchek-tyres-limited-and-natio | pass | 14 | 7392 | 7392 | 6 (971/1328/1216/1168/1318/1390) | 1.0 | - | LIMITED (NATIONALISATION) ACT, 1984 |
| the-income-tax-act-1961.en.pdf | review | 880 | 503734 | 501079 | 419 (1110/1222/1111/1103/1103/1102/1105/1100…) | 0.95 | review, chunk9_ends_mid_sentence, chunk25_ends_mid_sentence, chunk31_ends_mid_sentence, chunk35_ends_mid_sentence, chunk37_ends_mid_sentence, chunk38_ends_mid_sentence, chunk57_ends_mid_sentence, chunk58_ends_mid_sentence, chunk63_ends_mid_sentence, chunk68_ends_mid_sentence, chunk73_ends_mid_sentence, chunk75_ends_mid_sentence, chunk82_ends_mid_sentence, chunk83_ends_mid_sentence, chunk85_ends_mid_sentence, chunk91_ends_mid_sentence, chunk100_ends_mid_sentence, chunk101_ends_mid_sentence, chunk104_ends_mid_sentence, chunk106_ends_mid_sentence, chunk107_ends_mid_sentence, chunk116_ends_mid_sentence, chunk118_ends_mid_sentence, chunk129_ends_mid_sentence, chunk133_ends_mid_sentence, chunk135_ends_mid_sentence, chunk136_ends_mid_sentence, chunk144_ends_mid_sentence, chunk145_ends_mid_sentence, chunk147_ends_mid_sentence, chunk148_ends_mid_sentence, chunk155_ends_mid_sentence, chunk157_ends_mid_sentence, chunk164_ends_mid_sentence, chunk165_ends_mid_sentence, chunk173_ends_mid_sentence, chunk179_ends_mid_sentence, chunk181_ends_mid_sentence, chunk194_ends_mid_sentence, chunk196_ends_mid_sentence, chunk201_ends_mid_sentence, chunk208_ends_mid_sentence, chunk210_ends_mid_sentence, chunk215_ends_mid_sentence, chunk216_ends_mid_sentence, chunk220_ends_mid_sentence, chunk225_ends_mid_sentence, chunk234_ends_mid_sentence, chunk238_ends_mid_sentence, chunk241_ends_mid_sentence, chunk246_ends_mid_sentence, chunk247_ends_mid_sentence, chunk250_ends_mid_sentence, chunk257_ends_mid_sentence, chunk259_ends_mid_sentence, chunk262_ends_mid_sentence, chunk268_ends_mid_sentence, chunk275_ends_mid_sentence, chunk281_ends_mid_sentence, chunk284_ends_mid_sentence, chunk287_ends_mid_sentence, chunk304_ends_mid_sentence, chunk306_ends_mid_sentence, chunk318_ends_mid_sentence, chunk344_ends_mid_sentence, chunk346_ends_mid_sentence, chunk357_ends_mid_sentence, chunk359_ends_mid_sentence, chunk373_mid_section_start, chunk374_ends_mid_sentence, chunk379_ends_mid_sentence, chunk381_ends_mid_sentence, chunk382_ends_mid_sentence, chunk383_ends_mid_sentence, chunk384_ends_mid_sentence, chunk392_ends_mid_sentence, chunk404_ends_mid_sentence, chunk418_ends_mid_sentence | THE INCOME-TAX ACT, 1961 |
| the-indecent-representation-of-wom | pass | 4 | 1593 | 1512 | 1 (1512) | 1.0 | - | THE INDECENT REPRESENTATION OF WOMEN (PROHIBITION) ACT, 1986 |
| the-india-international-arbitratio | pass | 13 | 5949 | 5949 | 5 (1147/1183/1158/1259/1202) | 1.0 | - | CENTRE ACT, 2019 |
| the-indian-antarctic-act-2022.en.p | pass | 28 | 10326 | 10326 | 9 (1205/1366/1109/1352/1426/1103/1108/1101…) | 1.0 | - | The Indian Antarctic Act, 2022 |
| the-indian-council-of-world-affair | pass | 12 | 4728 | 4728 | 4 (1446/1395/1158/726) | 1.0 | - | THE INDIAN COUNCIL OF WORLD AFFAIRS ACT, 2001 |
| the-indian-easements-act-1882.en.p | pass | 20 | 11392 | 11030 | 9 (1163/1245/1369/1201/1127/1131/1251/1113…) | 0.98 | chunk8_ends_mid_sentence | THE INDIAN EASEMENTS ACT, 1882 |
| the-indian-easements-extenstion-ac | review | 2 | 487 | 487 | 1 (486) | - | short(<500), review | THE INDIAN EASEMENTS (EXTENSION) ACT, 1961 |
| the-indian-electricity-act-1910.en | review | 66 | 19753 | 19340 | 18 (887/1167/911/1094/613/935/1255/1213…) | 0.62 | missing_sections?, review, chunk0_ends_mid_sentence, chunk2_ends_mid_sentence, chunk3_ends_mid_sentence, chunk4_ends_mid_sentence, chunk5_ends_mid_sentence, chunk10_ends_mid_sentence, chunk12_ends_mid_sentence, chunk15_mid_section_start, chunk16_mid_section_start, chunk17_mid_section_start, chunk17_ends_mid_sentence | THE INDIAN ELECTRICITY ACT, 1910 |
| the-indian-fisheries-act-1897.en.p | pass | 4 | 1035 | 1035 | 1 (1034) | 1.0 | - | The Indian Fisheries Act, 1897 |
| the-indian-forest-act-1927.en.pdf | pass | 82 | 45202 | 45202 | 41 (1245/685/1240/1366/1255/671/1132/1229…) | 1.0 | chunk7_ends_mid_sentence, chunk9_mid_section_start, chunk15_mid_section_start, chunk18_ends_mid_sentence, chunk19_ends_mid_sentence, chunk20_ends_mid_sentence, chunk22_mid_section_start, chunk23_mid_section_start, chunk24_mid_section_start, chunk27_ends_mid_sentence, chunk29_mid_section_start, chunk31_ends_mid_sentence, chunk32_ends_mid_sentence, chunk35_ends_mid_sentence, chunk36_ends_mid_sentence, chunk39_mid_section_start | THE INDIAN FOREST ACT, 1927 |
| the-indian-institute-of-management | pass | 26 | 11407 | 11302 | 9 (1365/1130/1486/1230/1356/1184/1238/1110…) | 1.0 | chunk7_ends_mid_sentence | The Indian Institutes of Management Act, 2017 |
| the-indian-institute-of-petroleum- | pass | 12 | 6419 | 6419 | 5 (1212/1436/1202/1100/1469) | 1.0 | - | THE INDIAN INSTITUTE OF PETROLEUM AND ENERGY ACT, 2017 |
| the-indian-institutes-of-informati | pass | 22 | 9437 | 9194 | 8 (1241/1264/1268/1108/1236/1108/1104/863) | 1.0 | - | THE INDIAN INSTITUTES OF INFORMATION TECHNOLOGY ACT, 2014 |
| the-indian-institutes-of-informati | pass | 22 | 10254 | 9534 | 8 (1368/969/1212/1180/1345/1241/1165/1053) | 1.0 | chunk6_ends_mid_sentence | Technology (Public-private Partnership) Act, 2017. |
| the-indian-lunacy-act-1912.en.pdf | pass | 39 | 16050 | 16050 | 13 (1241/1174/1202/1140/1476/1166/1127/1209…) | 0.93 | chunk1_ends_mid_sentence, chunk3_ends_mid_sentence, chunk7_ends_mid_sentence | Indian Lunacy Act, 1912 |
| the-indian-maritime-university-act | pass | 38 | 19811 | 19811 | 16 (1160/1441/1100/1125/1186/1136/1152/1192…) | 1.0 | chunk15_ends_mid_sentence | THE INDIAN MARITIME UNIVERSITY ACT, 2008 |
| the-indian-medical-council-act-195 | pass | 167 | 38462 | 20418 | 17 (1399/1105/1228/976/1174/1213/1134/1101…) | 1.0 | chunk11_mid_section_start, chunk16_ends_mid_sentence | THE INDIAN MEDICAL COUNCIL ACT, 1956 |
| the-indian-medicine-central-counci | pass | 45 | 14861 | 9133 | 8 (1442/1124/1134/1186/1132/1166/1115/827) | 0.43 | missing_sections?, chunk4_ends_mid_sentence | THE INDIAN MEDICINE CENTRAL COUNCIL ACT, 1970 |
| the-indian-museum-act-1910.en.pdf | pass | 7 | 2801 | 2801 | 2 (1135/1666) | 1.0 | chunk1_ends_mid_sentence | THE INDIAN MUSEUM ACT, 1910 |
| the-indian-naval-armament-act-1923 | pass | 5 | 2430 | 2430 | 2 (1115/1315) | 1.0 | chunk0_ends_mid_sentence | THE INDIAN NAVAL ARMAMENT ACT, 1923 |
| the-indian-nursing-council-act-194 | pass | 19 | 7194 | 7062 | 6 (1149/1235/1194/1114/1148/1217) | 0.65 | missing_sections? | THE INDIAN NURSING COUNCIL ACT, 1947 |
| the-indian-partnership-act-1932.en | pass | 35 | 14898 | 14806 | 13 (1112/1108/1180/1169/1190/1176/906/1411…) | 1.0 | chunk0_ends_mid_sentence, chunk6_ends_mid_sentence, chunk7_ends_mid_sentence, chunk9_ends_mid_sentence, chunk11_ends_mid_sentence | THE INDIAN PARTNERSHIP ACT, 1932 |
| the-indian-ports-act-2025.en.pdf | pass | 38 | 16658 | 16658 | 14 (1180/1266/1103/1104/1417/1402/1108/1139…) | 1.0 | chunk12_ends_mid_sentence | The Indian Ports Act, 2025 |
| the-indian-registration-act-1908.e | pass | 29 | 13585 | 13585 | 12 (1242/1134/1322/1125/1118/1126/1118/1140…) | 1.0 | chunk6_ends_mid_sentence, chunk10_ends_mid_sentence | THE REGISTRATION ACT, 1908 |
| the-indian-reserve-forces-act-1888 | pass | 4 | 1733 | 1733 | 1 (1733) | 1.0 | - | THE INDIAN RESERVE FORCES ACT, 1888 |
| the-indian-soldiers-litigation-act | pass | 5 | 2821 | 2821 | 2 (1232/1589) | 1.0 | - | THE INDIAN SOLDIERS (LITIGATION) ACT, 1925 |
| the-indian-stamp-act-1899.en (1).p | review | 356 | 126830 | 125806 | 109 (1145/1446/1105/1286/1347/1295/1437/1100…) | 1.0 | review, chunk1_ends_mid_sentence, chunk2_ends_mid_sentence, chunk5_mid_section_start, chunk6_ends_mid_sentence, chunk20_mid_section_start, chunk21_mid_section_start, chunk22_mid_section_start, chunk23_mid_section_start, chunk24_mid_section_start, chunk25_ends_mid_sentence, chunk26_ends_mid_sentence, chunk27_ends_mid_sentence, chunk30_ends_mid_sentence, chunk41_ends_mid_sentence, chunk49_mid_section_start, chunk53_ends_mid_sentence, chunk58_ends_mid_sentence, chunk63_ends_mid_sentence, chunk66_ends_mid_sentence, chunk69_ends_mid_sentence, chunk71_ends_mid_sentence, chunk73_ends_mid_sentence, chunk80_ends_mid_sentence, chunk83_mid_section_start, chunk85_mid_section_start, chunk85_ends_mid_sentence, chunk87_mid_section_start, chunk91_ends_mid_sentence, chunk95_mid_section_start, chunk96_mid_section_start, chunk97_mid_section_start, chunk98_mid_section_start, chunk99_mid_section_start, chunk100_mid_section_start, chunk101_mid_section_start, chunk102_mid_section_start, chunk103_mid_section_start, chunk104_mid_section_start, chunk105_mid_section_start, chunk106_mid_section_start, chunk107_mid_section_start | THE INDIAN STAMP ACT, 1899 |
| the-indian-stamp-act-1899.en.pdf | review | 356 | 126830 | 125806 | 109 (1145/1446/1105/1286/1347/1295/1437/1100…) | 1.0 | review, chunk1_ends_mid_sentence, chunk2_ends_mid_sentence, chunk5_mid_section_start, chunk6_ends_mid_sentence, chunk20_mid_section_start, chunk21_mid_section_start, chunk22_mid_section_start, chunk23_mid_section_start, chunk24_mid_section_start, chunk25_ends_mid_sentence, chunk26_ends_mid_sentence, chunk27_ends_mid_sentence, chunk30_ends_mid_sentence, chunk41_ends_mid_sentence, chunk49_mid_section_start, chunk53_ends_mid_sentence, chunk58_ends_mid_sentence, chunk63_ends_mid_sentence, chunk66_ends_mid_sentence, chunk69_ends_mid_sentence, chunk71_ends_mid_sentence, chunk73_ends_mid_sentence, chunk80_ends_mid_sentence, chunk83_mid_section_start, chunk85_mid_section_start, chunk85_ends_mid_sentence, chunk87_mid_section_start, chunk91_ends_mid_sentence, chunk95_mid_section_start, chunk96_mid_section_start, chunk97_mid_section_start, chunk98_mid_section_start, chunk99_mid_section_start, chunk100_mid_section_start, chunk101_mid_section_start, chunk102_mid_section_start, chunk103_mid_section_start, chunk104_mid_section_start, chunk105_mid_section_start, chunk106_mid_section_start, chunk107_mid_section_start | THE INDIAN STAMP ACT, 1899 |
| the-indian-statistical-institute-a | pass | 4 | 1834 | 1834 | 1 (1834) | 1.0 | chunk0_oversize | THE INDIAN STATISTICAL INSTITUTE ACT, 1959 |
| the-indian-succession-act-1925.en. | pass | 103 | 57759 | 57759 | 49 (1110/1107/1104/1107/1112/1160/1285/1122…) | 0.99 | chunk14_ends_mid_sentence | The Indian Succession Act, 1925 |
| the-indian-telegraph-act-1885.en.p | pass | 15 | 8075 | 8075 | 7 (1109/1121/1159/1103/1445/1124/1013) | 0.15 | missing_sections?, chunk0_ends_mid_sentence | THE INDIAN TELEGRAPH ACT, 1885 |
| the-indian-tolls-army-and-air-forc | pass | 5 | 2232 | 2232 | 2 (1483/748) | 1.0 | - | THE INDIAN TOLLS (ARMY AND AIR FORCE) ACT, 1901 |
| the-indian-treasure-trove-act-1878 | pass | 7 | 2952 | 2952 | 3 (1140/1177/635) | 1.0 | chunk2_ends_mid_sentence | THE INDIAN TREASURE-TROVE ACT, 1878 |
| the-indian-trust-act-1882.en.pdf | pass | 24 | 13335 | 13335 | 11 (1241/1316/1245/1444/1188/1135/1138/1213…) | 1.0 | - | THE INDIAN TRUSTS ACT, 1882 |
| the-indian-veterinary-council-act- | pass | 40 | 15228 | 14424 | 12 (1448/1119/1181/1120/1153/1122/1144/1250…) | 0.87 | missing_sections?, chunk11_ends_mid_sentence | THE INDIAN VETERINARY COUNCIL ACT, 1984 |
| the-indian-wild-life-protection-ac | pass | 85 | 35903 | 29507 | 25 (1227/1168/1148/1387/1192/1347/1200/1182…) | 0.97 | chunk0_ends_mid_sentence, chunk7_ends_mid_sentence, chunk10_ends_mid_sentence, chunk14_ends_mid_sentence, chunk18_ends_mid_sentence | THE WILD LIFE (PROTECTION) ACT, 1972 |
| the-indian-wireless-telegraphy-act | pass | 4 | 1542 | 1542 | 1 (1542) | 1.0 | - | THE INDIAN WIRELESS TELEGRAPHY ACT, 1933 |
| the-indira-gandhi-national-open-un | pass | 22 | 11208 | 11208 | 9 (1227/1210/1115/1175/1104/1429/1097/1168…) | 1.0 | chunk1_ends_mid_sentence, chunk4_ends_mid_sentence | THE INDIRA GANDHI NATIONAL OPEN UNIVERSITY ACT, 1985 |
| the-indira-gandhi-national-tribal- | pass | 33 | 17387 | 17387 | 14 (1143/1183/1279/1251/1278/1192/1395/1339…) | 1.0 | chunk1_ends_mid_sentence | THE INDIRA GANDHI NATIONAL TRIBAL UNIVERSITY ACT, 2007 |
| the-indo-tibetan-border-police-for | pass | 41 | 22957 | 22957 | 20 (1101/1109/1336/1223/1145/1252/1161/1118…) | 1.0 | chunk1_ends_mid_sentence, chunk8_ends_mid_sentence, chunk15_ends_mid_sentence | The Indo-Tibetan Border Police Force Act, 1992 |
| the-industrial-development-bank-tr | pass | 7 | 3426 | 3426 | 3 (1338/1242/846) | 1.0 | - | THE INDUSTRIAL DEVELOPMENT BANK (TRANSFER OF UNDERTAKING AND |
| the-industrial-disputes-act-1947.e | pass | 45 | 26200 | 26200 | 21 (1108/1403/1372/1237/1270/1135/1484/1278…) | 1.0 | chunk5_ends_mid_sentence, chunk11_ends_mid_sentence, chunk13_ends_mid_sentence | THE INDUSTRIAL DISPUTES ACT, 1947 |
| the-industrial-disputes-banking-an | pass | 3 | 953 | 953 | 1 (953) | 1.0 | - | THE INDUSTRIAL DISPUTES (BANKING AND INSURANCE COMPANIES) AC |
| the-industrial-finance-corporation | pass | 7 | 2340 | 2261 | 2 (1095/1166) | 1.0 | - | The Industrial Finance Corporation (Transfer of Undertaking  |
| the-industries-development-and-reg | pass | 41 | 19656 | 18726 | 15 (1310/1286/1103/1394/1120/1472/971/1282…) | 0.87 | missing_sections?, chunk0_ends_mid_sentence, chunk1_ends_mid_sentence, chunk3_ends_mid_sentence, chunk4_ends_mid_sentence, chunk7_ends_mid_sentence | The Industries (Development and Regulation) Act, 1951 |
| the-industries-development-and-reg | pass | 54 | 17747 | 16990 | 14 (1175/1321/1440/1339/1244/1441/1125/945…) | 0.95 | chunk5_ends_mid_sentence | The Industries(Development and Regulation) Act, 1951 |
| the-infant-milk-substitutes-feedin | pass | 11 | 5579 | 5475 | 5 (1162/1187/1188/1247/689) | 1.0 | - | es, Feeding Bottles and Infant Foods (Regulation of Producti |
| the-inflammable-substances-act-195 | pass | 6 | 1118 | 1040 | 1 (1040) | 1.0 | - | The Inflammable Substances Act, 1952 |
| the-inland-vessels-act-1917.en.pdf | pass | 37 | 19701 | 19596 | 16 (1103/1123/1205/1175/1118/1106/1453/1107…) | 1.0 | chunk1_ends_mid_sentence, chunk6_ends_mid_sentence, chunk12_ends_mid_sentence, chunk13_ends_mid_sentence, chunk14_ends_mid_sentence | THE INLAND VESSELS ACT, 1917 |
| the-inland-vessels-act-2021.en.pdf | pass | 50 | 25881 | 25634 | 23 (1128/1048/1474/1112/1111/1361/1183/1153…) | 1.0 | chunk2_mid_section_start, chunk4_ends_mid_sentence, chunk12_ends_mid_sentence, chunk13_ends_mid_sentence, chunk19_mid_section_start | The Inland Vessels Act, 2021 |
| the-insecticides-act-1968.en.pdf | pass | 46 | 14236 | 9226 | 8 (1159/1144/1190/1111/1109/1296/1352/865) | 1.0 | - | THE INSECTICIDES ACT, 1968 |
| the-insolvency-and-bankruptcy-code | review | 174 | 78732 | 78183 | 65 (1101/1353/793/1273/1424/1355/1110/1288…) | 0.96 | review, chunk34_ends_mid_sentence, chunk36_ends_mid_sentence | The Insolvency and Bankruptcy Code, 2016 |
| the-institute-of-teaching-and-rese | pass | 12 | 5177 | 5177 | 4 (1289/1241/1112/1534) | 1.0 | - | THE INSTITUTE OF TEACHING AND RESEARCH IN AYURVEDA ACT, 2020 |
| the-institutes-of-technology-act-1 | pass | 21 | 10874 | 10874 | 9 (1183/1048/1273/1176/1253/1232/1413/1416…) | 1.0 | - | THE INSTITUTES OF TECHNOLOGY ACT, 1961 |
| the-insurance-regulatory-and-devel | pass | 37 | 16549 | 16440 | 14 (1181/1153/1161/1131/1232/1363/1145/1159…) | 0.49 | missing_sections?, chunk2_ends_mid_sentence | 1 The Insurance Regulatory and Development Authority Act, 19 |
| the-integrated-goods-and-services- | pass | 23 | 11342 | 11342 | 10 (1028/1081/1101/1426/1236/1177/1209/1184…) | 1.0 | chunk1_ends_mid_sentence, chunk3_ends_mid_sentence | The Integrated Goods and Services Tax Act, 2017 |
| the-intelligence-organisations-res | pass | 3 | 958 | 958 | 1 (958) | 1.0 | - | THE INTELLIGENCE ORGANISATIONS (RESTRICTION OF RIGHTS) ACT,  |
| the-inter-state-corporations-act-1 | pass | 4 | 1097 | 1097 | 1 (1097) | 1.0 | - | THE INTER-STATE CORPORATIONS ACT, 1957 |
| the-inter-state-migrant-workmen-re | pass | 18 | 7431 | 7431 | 6 (1475/1160/1148/1033/1331/1278) | 0.94 | chunk1_ends_mid_sentence, chunk2_ends_mid_sentence, chunk3_ends_mid_sentence | THE INTER-STATE MIGRANT WORKMEN (REGULATION OF EMPLOYMENT AN |
| the-inter-state-river-water-disput | pass | 6 | 3247 | 3247 | 3 (1118/1367/762) | 1.0 | - | THE INTER-STATE RIVER WATER DISPUTES ACT, 1956 |
| the-interest-act-1978.en.pdf | pass | 3 | 1208 | 1208 | 1 (1207) | 1.0 | - | THE INTEREST ACT, 1978 |
| the-interest-tax-act-1974.en.pdf | pass | 16 | 9763 | 9763 | 8 (1230/1247/1004/1210/1364/1259/1247/1202) | 1.0 | chunk0_ends_mid_sentence | THE INTEREST-TAX ACT, 1974 |
| the-international-development-asso | pass | 4 | 1316 | 1316 | 1 (1316) | 1.0 | - | Development Association (Status, Immunities and Privileges)  |
| the-international-finance-corporat | pass | 4 | 1473 | 1473 | 1 (1473) | - | - | NCE CORPORATION (STATUS, IMMUNITIES AND PRIVILEGES) ACT, 195 |
| the-international-financial-servic | pass | 21 | 7709 | 7709 | 7 (1138/1091/1107/1184/1103/1221/865) | 1.0 | - | THE INTERNATIONAL FINANCIAL SERVICES CENTRES AUTHORITY ACT,  |
| the-international-financial-servic | pass | 21 | 7709 | 7709 | 7 (1138/1091/1107/1184/1103/1221/865) | 1.0 | - | THE INTERNATIONAL FINANCIAL SERVICES CENTRES AUTHORITY ACT,  |
| the-international-monetary-fund-an | pass | 8 | 3120 | 3120 | 3 (1223/1189/706) | 1.0 | chunk2_ends_mid_sentence | THE INTERNATIONAL MONETARY FUND AND BANK ACT, 1945 |
| the-jallianwala-bagh-national-memo | pass | 8 | 2396 | 2301 | 2 (1423/877) | 1.0 | - | The Jallianwala Bagh National Memorial Act, 1951 |
| the-jamia-millia-islamia-act-1988. | pass | 36 | 16610 | 16610 | 13 (1190/1224/1232/1175/1236/1489/1186/1276…) | 1.0 | chunk4_ends_mid_sentence, chunk12_ends_mid_sentence | The Jamia Millia Islamia Act, 1988 |
| the-jawaharlal-nehru-university-ac | pass | 28 | 12738 | 12738 | 11 (1193/1175/1116/1190/1250/1310/1088/1115…) | 1.0 | - | THE JAWAHARLAL NEHRU UNIVERSITY ACT, 1966 |
| the-judges-inquiry-act-1968.en.pdf | pass | 4 | 1697 | 1697 | 1 (1697) | 1.0 | - | THE JUDGES (INQUIRY) ACT, 1968 |
| the-judges-protection-act-1985.en. | review | 2 | 394 | 394 | 1 (394) | - | short(<500), review | THE JUDGES (PROTECTION) ACT, 1985 |
| the-jute-companies-nationalisation | pass | 13 | 6827 | 6827 | 6 (1447/1178/1241/1103/1166/692) | 1.0 | chunk3_ends_mid_sentence | THE JUTE COMPANIES (NATIONALISATION) ACT, 1980 |
| the-jute-packaging-materials-compu | pass | 5 | 2327 | 2327 | 2 (1134/1193) | 1.0 | - | THE JUTE PACKAGING MATERIALS (COMPULSORY USE IN PACKING COMM |
| the-juvenile-justice-care-and-prot | pass | 48 | 27596 | 27596 | 22 (1291/1352/1139/1416/1360/1151/1189/1231…) | 1.0 | chunk0_ends_mid_sentence, chunk2_ends_mid_sentence | THE JUVENILE JUSTICE (CARE AND PROTECTION OF CHILDREN) ACT,  |
| the-juvenile-justice-care-and-prot | pass | 7 | 3217 | 3217 | 3 (1183/1153/879) | 0.88 | missing_sections?, chunk2_ends_mid_sentence | AMENDMENT ACT, 2006 |
| the-kalakshetra-foundation-act-199 | pass | 20 | 6547 | 5617 | 5 (1346/1181/1179/1173/738) | 1.0 | - | The Kalakshetra Foundation Act, 1993 |
| the-kazis-act-1880.en.pdf | pass | 3 | 816 | 816 | 1 (816) | 1.0 | - | THE KAZIS ACT, 1880 |
| the-khaddar-protection-of-name-act | review | 5 | 454 | 454 | 1 (454) | - | short(<500), review | The Khaddar (Protection of Name) Act, 1950 |
| the-khadi-and-village-industries-c | pass | 15 | 7152 | 7152 | 6 (1202/1133/1323/1285/1198/1011) | 1.0 | chunk0_ends_mid_sentence, chunk4_ends_mid_sentence | THE KHADI AND VILLAGE INDUSTRIES COMMISSION ACT, 1956 |
| the-khuda-bakhsh-oriental-public-l | pass | 11 | 4565 | 4480 | 4 (1267/1181/1123/909) | 1.0 | - | The Khuda Bakhsh Oriental Public Library Act, 1969 |
| the-king-of-oudh-s-estate-act-1887 | review | 2 | 460 | 460 | 1 (460) | - | short(<500), review | S ESTATE ACT, 1887 |
| the-king-of-oudh-s-estate-act-1888 | review | 2 | 534 | 534 | 1 (534) | - | review | no_title |
| the-king-of-oudh-s-estate-validati | pass | 24 | 9376 | 8837 | 8 (951/894/1098/1176/1150/910/1278/1379) | 0.05 | missing_sections?, chunk3_mid_section_start | King of Oudh’s Estate Validation Act, 1917 |
| the-koodamanickam-devaswom-act-200 | pass | 20 | 6744 | 6744 | 5 (1355/1448/1122/1114/1704) | 0.65 | missing_sections?, chunk0_ends_mid_sentence, chunk2_ends_mid_sentence, chunk3_ends_mid_sentence, chunk4_ends_mid_sentence | ACT 2 OF 2007 * lliE KOODALMANICKAM DEVASWOM ACT, 2005 |
| the-krishi-utpadan-mandi-adhiniyam | pass | 56 | 23513 | 22952 | 18 (1307/1227/1176/1423/1034/1231/1076/1373…) | 0.72 | missing_sections?, chunk0_ends_mid_sentence, chunk1_ends_mid_sentence, chunk2_ends_mid_sentence, chunk3_ends_mid_sentence, chunk5_ends_mid_sentence, chunk7_ends_mid_sentence, chunk8_ends_mid_sentence, chunk10_ends_mid_sentence, chunk11_ends_mid_sentence, chunk12_ends_mid_sentence, chunk13_ends_mid_sentence, chunk14_ends_mid_sentence, chunk15_ends_mid_sentence, chunk16_ends_mid_sentence, chunk17_ends_mid_sentence | U. P. Act No. 10 of 1970 |
| the-labour-laws-simplification-of- | pass | 12 | 3207 | 3116 | 3 (1219/1214/683) | 1.0 | chunk1_ends_mid_sentence | Establishments Act, 1988 |
| the-lady-hardinge-medical-college- | pass | 7 | 3700 | 3700 | 3 (1149/1274/1277) | 1.0 | - | MISCELLANEOUS PROVISIONS ACT, 1977 |
| the-lalit-kala-akadami-taking-over | pass | 9 | 3287 | 3206 | 3 (973/1154/1079) | 1.0 | - | THE LALIT KALA AKADAMI (TAKING OVER OF MANAGEMENT) ACT, 1997 |
| the-land-acquisition-amendment-and | pass | 3 | 793 | 793 | 1 (793) | 1.0 | - | THE LAND ACQUISITION (AMENDMENT AND VALIDATION) ACT, 1967 |
| the-land-improvement-loans-act-188 | pass | 6 | 2575 | 2575 | 2 (1157/1418) | 1.0 | chunk0_ends_mid_sentence | THE LAND IMPROVEMENT LOANS ACT, 1883 |
| the-land-improvement-loans-extensi | reject | 1 | 263 | 0 | 0 () | - | - | Land Improve- extent and ment Loans (Extension to Mizo and U |
| the-land-ports-authority-of-india- | pass | 12 | 5748 | 5748 | 5 (1131/1254/1102/1479/781) | 1.0 | chunk1_ends_mid_sentence, chunk3_ends_mid_sentence | THE LAND PORTS AUTHORITY OF INDIA ACT, 2010 |
| the-laws-local-extent-act-1874.en. | pass | 23 | 6416 | 5036 | 4 (1225/1174/1154/1482) | 1.0 | chunk3_ends_mid_sentence | THE LAWS LOCAL EXTENT ACT, 1874 |
| the-leaders-and-chief-whips-of-rec | pass | 6 | 1118 | 1028 | 1 (1028) | 1.0 | - | Groups in Parliament (Facilities) Act, 1998 |
| the-legal-metrology-act-2009.en (1 | pass | 21 | 11368 | 11274 | 9 (1052/1224/1435/1199/1204/1285/1488/1220…) | 1.0 | - | The Legal Metrology Act, 2009 |
| the-legal-metrology-act-2009.en.pd | pass | 21 | 11368 | 11274 | 9 (1052/1224/1435/1199/1204/1285/1488/1220…) | 1.0 | - | The Legal Metrology Act, 2009 |
| the-legal-practitioners-act-1879.e | pass | 7 | 1622 | 1474 | 1 (1473) | 1.0 | - | THE LEGAL PRACTITIONERS ACT, 1879 |
| the-legal-services-authorities-act | pass | 19 | 9322 | 9322 | 8 (1334/1328/1272/1299/1155/1165/1200/564) | 1.0 | chunk4_ends_mid_sentence | THE LEGAL SERVICES AUTHORITIES ACT, 1987 |
| the-legal-tender-inscribed-notes-a | review | 2 | 353 | 353 | 1 (353) | - | short(<500), review | THE LEGAL TENDER (INSCRIBED NOTES) ACT, 1964 |
| the-life-insurance-corporation-act | pass | 52 | 29179 | 29179 | 25 (1248/1101/1374/1470/1783/1275/1298/1286…) | 1.0 | chunk5_ends_mid_sentence, chunk9_ends_mid_sentence, chunk15_ends_mid_sentence, chunk21_ends_mid_sentence, chunk23_mid_section_start | The Life Insurance Corporation Act, 1956 |
| the-life-insurance-corporation-mod | review | 2 | 333 | 333 | 1 (333) | - | short(<500), review | ification of settlements. 2 THE LIFE INSURANCE CORPORATION ( |
| the-limitation-act-1963.en.pdf | pass | 24 | 10940 | 10940 | 9 (1138/1136/1413/1142/1118/1119/1127/1147…) | 1.0 | - | THE LIMITATION ACT, 1963 |
| the-limited-liability-partnership- | pass | 43 | 22572 | 22270 | 18 (1335/1104/1116/1197/1308/1201/1394/1179…) | 0.99 | chunk0_ends_mid_sentence, chunk2_ends_mid_sentence, chunk4_ends_mid_sentence, chunk5_ends_mid_sentence, chunk13_ends_mid_sentence, chunk15_ends_mid_sentence, chunk16_ends_mid_sentence, chunk17_ends_mid_sentence | THE LIMITED LIABILITY PARTNERSHIP ACT, 2008 |
| the-live-stock-importation-act-189 | pass | 6 | 1291 | 1291 | 1 (1289) | 1.0 | - | The Live-stock Importation Act, 1898 |
| the-local-authorities-loans-act-19 | pass | 7 | 2129 | 2129 | 2 (1143/986) | 1.0 | chunk0_ends_mid_sentence, chunk1_ends_mid_sentence | THE LOCAL AUTHORITIES LOANS ACT, 1914 |
| the-lok-sahayak-sena-act-1956.en.p | pass | 3 | 1292 | 1292 | 1 (1292) | 1.0 | - | THE LOK SAHAYAK SENA ACT, 1956 |
| the-lokpal-and-lokayuktas-act-2013 | pass | 25 | 13755 | 13755 | 12 (906/1192/1203/1422/544/1162/1123/1247…) | 1.0 | chunk0_ends_mid_sentence, chunk4_ends_mid_sentence | THE LOKPAL AND LOKAYUKTAS ACT, 2013 |
| the-lotteries-regulation-act-1998. | pass | 7 | 1803 | 1803 | 1 (1803) | 1.0 | chunk0_oversize | The Lotteries (Regulation) Act, 1998 |
| the-lushai-hills-district-change-o | review | 5 | 510 | 444 | 1 (444) | - | short(<500), review | The Lushai Hills District (Change of Name) Act, 1954 |
| the-madhya-bharat-prohibition-of-a | pass | 4 | 2283 | 2283 | 2 (1127/1154) | 1.0 | - | The Madhya Bharat Prohibition of Associations Dangerous to t |
| the-madras-bengal-and-bombay-child | review | 2 | 270 | 270 | 1 (270) | - | short(<500), review | THE MADRAS, BENGAL AND BOMBAY CHILDREN (SUPPLEMENTARY) ACT,  |
| the-madras-city-civil-court-act-18 | pass | 4 | 1661 | 1661 | 1 (1661) | 1.0 | - | THE MADRAS CITY CIVIL COURT ACT, 1892 |
| the-madras-civil-courts-act-1873.e | pass | 8 | 3204 | 3036 | 3 (1109/1124/802) | 1.0 | - | in certain proceedings. 30. Vacation. SCHEDULE . — [Repealed |
| the-mahatma-gandhi-antarrashtriya- | pass | 33 | 14325 | 14325 | 12 (993/1379/1302/1248/1344/1151/1366/1183…) | 1.0 | chunk4_ends_mid_sentence, chunk5_ends_mid_sentence, chunk6_ends_mid_sentence, chunk7_ends_mid_sentence, chunk9_ends_mid_sentence, chunk10_ends_mid_sentence | Vishwavidyalaya Act, 1996 |
| the-mahatma-gandhi-national-rural- | pass | 18 | 8537 | 8282 | 7 (1154/1117/1358/1139/1270/1102/1137) | 1.0 | - | culties. SCHEDULE I. SCHEDULE II. 3 THE MAHATMA GANDHI NATIO |
| the-maintenance-and-welfare-of-par | pass | 9 | 4346 | 4346 | 4 (1411/1216/1153/565) | 1.0 | - | CITIZENS ACT, 2007 |
| the-maintenance-orders-enforcement | pass | 5 | 2742 | 2742 | 2 (1331/1411) | 1.0 | - | THE MAINTENANCE ORDERS ENFORCEMENT ACT, 1921 |
| the-major-port-authorities-act-202 | pass | 31 | 15924 | 15924 | 13 (885/1304/1185/1390/1446/1073/1114/1297…) | 1.0 | chunk5_ends_mid_sentence | The Major Port Authorities Act, 2021 |
| the-majority-act-1875.en.pdf | review | 2 | 464 | 464 | 1 (464) | 1.0 | short(<500), review | THE MAJORITY ACT, 1875 |
| the-malabar-district-board-tempora | pass | 3 | 543 | 543 | 1 (537) | - | - | THE aiALABAR DISTRICT BOARD (TEMPORARY PROVISIONS) ACT, 1957 |
| the-mangrol-and-manavadar-administ | pass | 40 | 10167 | 1861 | 1 (1861) | 0.52 | missing_sections?, chunk0_oversize | THE MANGROL AND MANAVADAR (ADMINISTRATION OF PROPERTY) ACT,  |
| the-manoeuvres-field-firing-and-ar | pass | 5 | 2316 | 2316 | 2 (1144/1171) | 1.0 | - | THE MANOEUVRES FIELD FIRING AND ARTILLERY PRACTICE ACT, 1938 |
| the-marine-aids-to-navigation-act- | pass | 20 | 7372 | 7291 | 6 (1421/1491/1127/1204/1183/865) | 1.0 | chunk5_ends_mid_sentence | The Marine Aids to Navigation Act, 2021 |
| the-marine-insurance-act-1963.en.p | pass | 21 | 11317 | 10801 | 9 (1111/1167/1136/1244/1299/1370/1145/835…) | 1.0 | chunk1_ends_mid_sentence, chunk3_ends_mid_sentence | THE MARINE INSURANCE ACT, 1963 |
| the-marine-products-export-develop | pass | 14 | 6274 | 6179 | 5 (1276/1150/1212/1439/1102) | 1.0 | chunk1_ends_mid_sentence, chunk4_ends_mid_sentence | Authority Act, 1972 |
| the-maritime-anti-piracy-act-2022. | pass | 8 | 2735 | 2735 | 2 (1104/1631) | 1.0 | - | The Maritime Anti-Piracy Act, 2022 |
| the-maritime-zones-of-india-regula | pass | 10 | 4478 | 4397 | 4 (1248/1457/1102/590) | 1.0 | - | The Maritime Zones of India (Regulation of Fishing by Foreig |
| the-marking-of-heavy-packages-act- | pass | 6 | 1395 | 1314 | 1 (1314) | 1.0 | - | The Marking of Heavy Packages Act, 1951 |
| the-maternity-benefit-act-1961.en. | pass | 12 | 4353 | 4353 | 3 (1480/1266/1554) | 0.97 | chunk2_ends_mid_sentence | THE MATERNITY BENEFIT ACT, 1961 |
| the-maternity-benefit-act-central- | pass | 10 | 5821 | 5821 | 5 (1151/1205/1324/1206/935) | 1.0 | - | THE MATERNITY BENEFIT ACT, 1961 |
| the-mediation-act-2023.en.pdf | pass | 33 | 12442 | 12281 | 10 (1477/1267/1112/1169/1175/1255/1235/1104…) | 0.73 | missing_sections?, chunk8_ends_mid_sentence | The Mediation Act, 2023 |
| the-medical-termination-of-pregnan | pass | 8 | 2684 | 2566 | 2 (1154/1411) | 1.0 | - | The Medical Termination of Pregnancy Act, 1971 |
| the-mental-healthcare-act-2017.en. | pass | 52 | 28144 | 27900 | 23 (1257/1240/1140/1223/1289/1234/1157/1183…) | 1.0 | chunk0_ends_mid_sentence, chunk12_ends_mid_sentence, chunk16_ends_mid_sentence, chunk20_ends_mid_sentence | THE MENTAL HEALTHCARE ACT, 2017 |
| the-merchant-shipping-act-2025.en. | review | 125 | 64587 | 64587 | 55 (1106/1102/677/1093/1340/1123/1107/1284…) | 1.0 | review, chunk2_ends_mid_sentence, chunk4_mid_section_start, chunk27_ends_mid_sentence, chunk34_ends_mid_sentence, chunk48_ends_mid_sentence, chunk51_ends_mid_sentence | The Merchant Shipping Act, 2025 |
| the-metro-railways-construction-of | pass | 19 | 9962 | 9962 | 8 (1300/1145/1128/1247/1437/1218/1133/1354) | 1.0 | chunk4_ends_mid_sentence, chunk7_ends_mid_sentence | THE METRO RAILWAYS (CONSTRUCTION OF WORKS) ACT, 1978 |
| the-metro-railways-operation-and-m | pass | 27 | 14174 | 14068 | 12 (1131/1269/1144/1101/1145/1190/1151/1116…) | 1.0 | - | The Metro Railways (Operation and Maintenance) Act, 2002 |
| the-micro-small-and-medium-enterpr | pass | 13 | 5997 | 5997 | 5 (1127/1196/1171/1088/1414) | 1.0 | chunk2_ends_mid_sentence | THE MICRO, SMALL AND MEDIUM ENTERPRISES DEVELOPMENT ACT, 200 |
| the-mines-act-1952.en.pdf | pass | 33 | 20012 | 20012 | 15 (1359/1165/1357/1410/1678/1170/1295/1369…) | 0.94 | chunk2_ends_mid_sentence, chunk3_ends_mid_sentence, chunk7_ends_mid_sentence, chunk9_ends_mid_sentence, chunk14_ends_mid_sentence | THE MINES ACT, 1952 |
| the-mines-and-minerals-development | pass | 61 | 28980 | 26126 | 21 (1108/1482/1423/822/813/1458/1246/1334…) | 1.0 | chunk6_ends_mid_sentence, chunk7_ends_mid_sentence, chunk8_ends_mid_sentence, chunk11_ends_mid_sentence, chunk13_ends_mid_sentence, chunk14_ends_mid_sentence, chunk15_ends_mid_sentence, chunk16_ends_mid_sentence, chunk20_ends_mid_sentence | 1 The Mines and Minerals (Development and Regulation) Act, 1 |
| the-minimum-wages-act-1948.en.pdf | pass | 17 | 8800 | 8166 | 6 (1378/1345/1217/1359/1276/1590) | 1.0 | - | THE MINIMUM WAGES ACT, 1948 |
| the-moorshedabad-act-1891.en.pdf | pass | 24 | 4252 | 4252 | 5 (575/1092/747/916/921) | 1.0 | chunk2_mid_section_start, chunk3_mid_section_start, chunk4_mid_section_start, chunk4_ends_mid_sentence | THE MOORSHEDABAD ACT, 1891 |
| the-motor-transport-workers-act-19 | review | 18 | 6324 | 6324 | 5 (1131/1112/1318/1101/1591) | 0.9 | review, chunk0_ends_mid_sentence, chunk4_ends_mid_sentence | denned in the Factories Act, 1948 |
| the-motor-vehicle-act-1939.en.pdf | review | 233 | 78368 | 78368 | 66 (1239/1123/1183/1194/1448/1066/1000/1267…) | 0.99 | review, chunk3_ends_mid_sentence, chunk11_ends_mid_sentence, chunk32_ends_mid_sentence, chunk36_ends_mid_sentence, chunk41_ends_mid_sentence, chunk47_ends_mid_sentence, chunk48_ends_mid_sentence, chunk53_ends_mid_sentence | THE MOTOR VEHICLES ACT, 1988 |
| the-motor-vehicles-act-1988.en.pdf | review | 175 | 73349 | 73215 | 61 (1102/1115/920/1134/1263/1208/1341/1475…) | 1.0 | review, chunk6_ends_mid_sentence, chunk16_ends_mid_sentence, chunk22_ends_mid_sentence, chunk47_ends_mid_sentence, chunk49_ends_mid_sentence | The Motor Vehicles Act, 1988 |
| the-motors-transport-workers-act-c | pass | 13 | 6630 | 6499 | 6 (1223/1116/1179/1249/1229/503) | 1.0 | chunk0_ends_mid_sentence | THE MOTOR TRANSPORT WORKERS ACT, 1961 |
| the-mp-anatomy-cheer-phaad-adhiniy | review | 7 | 1921 | 1921 | 1 (1920) | - | review, chunk0_oversize | no_title |
| the-mp-local-fund-audit-act-1973.e | reject | 18 | 54 | 54 | 0 () | - | - | needs_ocr,too_short,no_legislative_structure,no_title |
| the-multi-state-co-operative-socie | pass | 65 | 35794 | 35085 | 29 (1164/1290/1213/1316/1344/1189/1157/1385…) | 1.0 | chunk9_ends_mid_sentence | THE MULTI-STATE CO-OPERATIVE SOCIETIES ACT, 2002 |
| the-multimodal-transportation-of-g | pass | 15 | 5921 | 5827 | 5 (1126/1126/1231/1116/1228) | 1.0 | - | The Multimodal Transportation of Goods Act, 1993 |
| the-murshidabad-estate-administrat | pass | 9 | 4764 | 4764 | 4 (1106/1254/1195/1208) | 1.0 | - | THE MURSHIDABAD ESTATE ADMINISTRATION ACT, 1933 |
| the-muslim-women-protection-of-rig | pass | 4 | 1837 | 1837 | 1 (1837) | 1.0 | chunk0_oversize | THE MUSLIM WOMEN (PROTECTION OF RIGHTS ON DIVORCE) ACT, 1986 |
| the-muslim-women-protection-of-rig | pass | 3 | 748 | 670 | 1 (670) | 1.0 | - | THE MUSLIM WOMEN (PROTECTION OF RIGHTS ON MARRIAGE) ACT, 201 |
| the-mussalman-wakf-repeal-act-2025 | review | 5 | 349 | 349 | 1 (349) | - | short(<500), review | The Mussalman Wakf (Repeal) Act, 2025 |
| the-naga-hills-tuensang-area-act-1 | pass | 2 | 599 | 599 | 1 (599) | 1.0 | - | THE NAGA HILLS-TUENSANG AREA ACT, 1957 |
| the-nagarsena-kanun-evam-niyam-adh | reject | 23 | 6274 | 0 | 0 () | - | - | garbled_text,no_legislative_structure,no_title |
| the-nalanda-university-act-2010.en | pass | 13 | 7191 | 7191 | 6 (1186/1204/1281/1350/1185/985) | 1.0 | chunk2_ends_mid_sentence | THE NALANDA UNIVERSITY ACT, 2010 |
| the-narcotic-drugs-and-psychotropi | pass | 54 | 27793 | 26643 | 22 (1117/1006/1202/1302/1308/1199/1174/1114…) | 1.0 | chunk10_ends_mid_sentence | THE NARCOTIC DRUGS AND PSYCHOTROPIC SUBSTANCES, ACT, 1985 |
| the-narcotic-drugs-and-psychotropi | pass | 54 | 27793 | 26643 | 22 (1117/1006/1202/1302/1308/1199/1174/1114…) | 1.0 | chunk10_ends_mid_sentence | THE NARCOTIC DRUGS AND PSYCHOTROPIC SUBSTANCES, ACT, 1985 |
| the-national-bank-for-financing-in | pass | 27 | 12225 | 12225 | 10 (1281/1310/1099/665/1083/1362/1164/1492…) | 1.0 | chunk3_ends_mid_sentence, chunk5_mid_section_start, chunk6_ends_mid_sentence, chunk9_ends_mid_sentence | Development Act, 2021 |
| the-national-cadet-corps-act-1948. | pass | 4 | 1624 | 1624 | 1 (1624) | 1.0 | - | THE NATIONAL CADET CORPS ACT, 1948 |
| the-national-capital-region-planni | pass | 13 | 6078 | 6078 | 5 (1261/1207/1130/1132/1348) | 1.0 | - | THE NATIONAL CAPITAL REGION PLANNING BOARD ACT, 1985 |
| the-national-co-operative-developm | pass | 12 | 5694 | 5694 | 5 (1208/1143/1231/1401/709) | 1.0 | chunk4_ends_mid_sentence | THE NATIONAL CO-OPERATIVE DEVELOPMENT CORPORATION ACT, 1962 |
| the-national-commission-for-backwa | review | 2 | 338 | 338 | 1 (337) | - | short(<500), review | An Act to repeal the National Commission for Backward Classe |
| the-national-commission-for-homoeo | pass | 26 | 13438 | 13438 | 11 (1248/1374/1225/1225/1100/1140/1294/1169…) | 1.0 | - | THE NATIONAL COMMISSION FOR HOMOEOPATHY ACT, 2020 |
| the-national-commission-for-indian | pass | 29 | 14385 | 14385 | 12 (1310/1067/1143/1164/1121/1365/1113/1181…) | 1.0 | chunk11_ends_mid_sentence | THE NATIONAL COMMISSION FOR INDIAN SYSTEM OF MEDICINE ACT, 2 |
| the-national-commission-for-minori | pass | 8 | 2604 | 2523 | 2 (1445/1078) | 1.0 | - | The National Commission for Minorities Act, 1992 |
| the-national-commission-for-minori | pass | 10 | 4925 | 4925 | 4 (1239/1113/1296/1277) | 1.0 | - | INSTITUTIONS ACT, 2004 |
| the-national-commission-for-safai- | pass | 8 | 2490 | 2381 | 2 (1140/1240) | 1.0 | - | 1 The National Commission for Safai Karamcharis Act, 1993 (  |
| the-national-commission-for-women- | pass | 9 | 3016 | 2936 | 3 (1152/1174/610) | 1.0 | chunk0_ends_mid_sentence | The National Commission for Women Act, 1990 |
| the-national-company-limited-acqui | pass | 14 | 7379 | 7379 | 7 (895/1163/1120/1247/1127/1177/650) | 1.0 | - | THE NATIONAL COMPANY LIMITED (ACQUISITION AND TRANSFER OF UN |
| the-national-council-for-teacher-e | pass | 19 | 8316 | 8218 | 7 (1185/1164/1043/1378/1210/1141/1097) | 1.0 | chunk2_ends_mid_sentence | The National Council for Teacher Education Act, 1993 |
| the-national-dairy-development-boa | pass | 17 | 8929 | 8929 | 8 (1359/1350/826/1258/1115/1117/1149/755) | 1.0 | chunk2_ends_mid_sentence, chunk3_ends_mid_sentence | THE NATIONAL DAIRY DEVELOPMENT BOARD ACT, 1987 |
| the-national-dental-commission-act | pass | 39 | 16319 | 16319 | 14 (766/1440/1368/1244/1107/1057/1228/1276…) | 1.0 | chunk6_ends_mid_sentence, chunk9_ends_mid_sentence, chunk12_ends_mid_sentence, chunk13_ends_mid_sentence | The National Dental Commission Act, 2023 |
| the-national-food-security-act-201 | pass | 18 | 7531 | 7166 | 6 (1250/1151/1109/1173/1277/1203) | 1.0 | - | THE NATIONAL FOOD SECURITY ACT, 2013 |
| the-national-food-security-ordinan | review | 21 | 7566 | 6953 | 6 (1263/1036/1357/1254/1195/848) | 0.33 | missing_sections?, review, chunk1_ends_mid_sentence, chunk2_ends_mid_sentence, chunk3_ends_mid_sentence, chunk5_ends_mid_sentence | The National Food Security Ordinance, 2013 |
| the-national-forensic-sciences-uni | pass | 27 | 10520 | 10520 | 9 (1241/1262/1228/1150/1231/1233/1228/1117…) | 1.0 | chunk1_ends_mid_sentence, chunk2_ends_mid_sentence | THE NATIONAL FORENSIC SCIENCES UNIVERSITY ACT, 2020 |
| the-national-green-tribunal-act-20 | pass | 19 | 9040 | 9040 | 8 (1208/1085/1197/1426/1280/1208/1108/527) | 1.0 | chunk3_ends_mid_sentence, chunk4_ends_mid_sentence | THE NATIONAL GREEN TRIBUNAL ACT, 2010 |
| the-national-highways-act-1956.en. | pass | 28 | 11143 | 10576 | 9 (1104/1102/1118/1426/1114/1290/1442/1190…) | 1.0 | chunk4_ends_mid_sentence, chunk5_ends_mid_sentence, chunk6_ends_mid_sentence, chunk7_ends_mid_sentence | THE NATIONAL HIGHWAYS ACT, 1956 |
| the-national-housing-bank-act-1987 | pass | 38 | 22004 | 22004 | 18 (1258/1110/1121/1319/1240/1498/1307/1384…) | 1.0 | chunk3_ends_mid_sentence, chunk5_ends_mid_sentence, chunk15_ends_mid_sentence | THE NATIONAL HOUSING BANK ACT, 1987 |
| the-national-institute-of-mental-h | pass | 9 | 4588 | 4588 | 4 (1181/1250/1109/1045) | 1.0 | chunk3_ends_mid_sentence | NEURO-SCIENCES, BANGALORE ACT, 2012 |
| the-national-institute-of-pharmace | pass | 19 | 7725 | 7608 | 7 (1210/1142/1132/1213/1207/1102/602) | 1.0 | chunk2_ends_mid_sentence, chunk3_ends_mid_sentence, chunk5_ends_mid_sentence | 1 The National Institutes of Pharmaceutical Education And Re |
| the-national-institutes-of-design- | pass | 16 | 7566 | 7566 | 6 (1152/1159/1318/1284/1175/1477) | 1.0 | - | THE NATIONAL INSTITUTES OF DESIGN ACT, 2014 |
| the-national-institutes-of-food-te | pass | 22 | 7303 | 7240 | 6 (1268/1033/1235/1250/1262/1190) | 1.0 | - | Entrepreneurship and Management Act, 2021 |
| the-national-institutes-of-technol | pass | 19 | 7926 | 7285 | 6 (1254/1104/1112/1224/1150/1441) | 1.0 | - | RESEARCH ACT, 2007 |
| the-national-judicial-appointments | pass | 7 | 2087 | 2087 | 2 (1128/956) | 1.0 | chunk1_ends_mid_sentence | APPOINTMENTSCOMMISSION ACT, 2014 |
| the-national-jute-board-act-2008.e | pass | 11 | 5323 | 5323 | 4 (1363/1191/1465/1304) | 1.0 | - | THE NATIONAL JUTE BOARD ACT, 2008 |
| the-national-medical-commission-ac | pass | 31 | 14367 | 14367 | 12 (1314/1363/1244/1113/1429/1343/1181/1150…) | 1.0 | chunk5_ends_mid_sentence, chunk6_ends_mid_sentence, chunk7_ends_mid_sentence, chunk8_ends_mid_sentence | THE NATIONAL MEDICAL COMMISSION ACT, 2019 |
| the-national-nursing-and-midwifery | pass | 33 | 16462 | 16462 | 14 (752/1147/1123/1307/1245/987/1198/1201…) | 1.0 | chunk13_ends_mid_sentence | THE NATIONAL NURSING AND MIDWIFERY COMMISSION ACT, 2023 |
| the-national-security-guard-act-19 | pass | 35 | 20098 | 20098 | 17 (1122/1113/1223/1110/1104/1178/1376/1110…) | 1.0 | chunk7_ends_mid_sentence, chunk8_ends_mid_sentence | THE NATIONAL SECURITY GUARD ACT, 1986 |
| the-national-service-act-1972.en.p | pass | 19 | 9542 | 9542 | 8 (1316/889/1491/1235/1085/1123/1140/1261) | 1.0 | chunk2_ends_mid_sentence, chunk4_ends_mid_sentence, chunk5_ends_mid_sentence | The National Service Act, 1972 |
| the-national-sports-governance-act | pass | 21 | 9303 | 9142 | 7 (1365/1145/1304/1161/1233/1355/1579) | 1.0 | - | The National Sports Governance Act, 2025 |
| the-national-sports-university-act | pass | 29 | 16393 | 16393 | 14 (1050/1808/1282/1218/1111/1181/1221/1462…) | 1.0 | chunk1_ends_mid_sentence, chunk1_oversize, chunk11_ends_mid_sentence | THE NATIONAL SPORTS UNIVERSITY ACT, 2018 |
| the-national-tax-tribunal-act-2005 | pass | 14 | 6040 | 5957 | 5 (1257/1155/1109/1129/1307) | 1.0 | chunk3_ends_mid_sentence, chunk4_ends_mid_sentence | THE NATIONAL TAX TRIBUNAL ACT, 2005 |
| the-national-waterways-act-2016.en | pass | 17 | 4866 | 1082 | 1 (1082) | 1.0 | - | THE NATIONAL WATERWAYS ACT, 2016 |
| the-naval-and-aircraft-prize-act-1 | pass | 10 | 3900 | 3820 | 3 (1109/1474/1236) | 1.0 | - | The Naval and Aircraft Prize Act, 1971 |
| the-negotiable-instruments-act-188 | pass | 32 | 17317 | 17017 | 15 (1101/1265/1113/1139/1148/1257/1116/1194…) | 0.95 | chunk11_ends_mid_sentence | THE NEGOTIABLE INSTRUMENTS ACT, 1881 |
| the-nirharta-nivaran-adhiniyam-196 | reject | 9 | 1878 | 0 | 0 () | - | - | garbled_text,no_title |
| the-north-eastern-council-act-1971 | pass | 6 | 1473 | 1380 | 1 (1380) | 1.0 | - | The North-Eastern Council Act, 1971 |
| the-north-eastern-hill-university- | pass | 29 | 15291 | 15291 | 13 (1231/1334/1295/1120/1258/1008/1324/1303…) | 1.0 | - | THE NORTH-EASTERN HILL UNIVERSITY ACT, 1973 |
| the-northern-indian-ferries-act-18 | pass | 8 | 4248 | 4248 | 4 (1355/1244/1100/548) | 1.0 | - | THE NORTHERN INDIA FERRIES ACT, 1878 |
| the-notaries-act-1952.en.pdf | pass | 8 | 2644 | 2529 | 2 (1221/1308) | 1.0 | - | The Notaries Act, 1952 |
| the-oaths-act-1969.en.pdf | pass | 7 | 1746 | 1663 | 1 (1663) | 1.0 | - | The Oaths Act, 1969 |
| the-occupational-safety-health-and | pass | 84 | 45365 | 44955 | 38 (1105/1420/1077/1095/1073/1064/1107/1060…) | 1.0 | chunk2_mid_section_start, chunk3_mid_section_start, chunk4_mid_section_start, chunk5_mid_section_start, chunk6_mid_section_start, chunk12_ends_mid_sentence, chunk18_mid_section_start, chunk22_ends_mid_sentence, chunk31_oversize, chunk34_mid_section_start | Conditions Code, 2020 |
| the-official-language-act-1963-no- | pass | 3 | 1853 | 1853 | 1 (1852) | 0.89 | missing_sections?, chunk0_oversize | THE OFFICIAL LANGUAGES ACT, 1963 |
| the-official-secrets-act-1923.en ( | pass | 9 | 4901 | 4901 | 4 (1108/1298/1107/1387) | 1.0 | chunk1_ends_mid_sentence | THE OFFICIAL SECRETS ACT, 1923 |
| the-official-secrets-act-1923.en.p | pass | 9 | 4901 | 4901 | 4 (1108/1298/1107/1387) | 1.0 | chunk1_ends_mid_sentence | THE OFFICIAL SECRETS ACT, 1923 |
| the-official-trusteers-act-1913.en | pass | 11 | 5159 | 5159 | 5 (1188/1148/1139/1161/523) | 1.0 | chunk4_ends_mid_sentence | THE OFFICIAL TRUSTEES ACT, 1913 |
| the-offshore-areas-mineral-develop | pass | 21 | 11336 | 11181 | 10 (995/1102/1195/1034/1270/1051/1016/1393…) | 1.0 | chunk5_ends_mid_sentence, chunk7_ends_mid_sentence | THE OFFSHORE AREAS MINERAL (DEVELOPMENT AND REGULATION) ACT, |
| the-oil-and-natural-gas-commission | pass | 7 | 2447 | 2447 | 2 (1055/1392) | 1.0 | - | The Oil and Natural Gas Commission (Transfer of Undertaking  |
| the-oil-industry-development-act-1 | pass | 15 | 7184 | 7089 | 6 (1242/1148/1404/1158/1211/926) | 1.0 | - | THE OIL INDUSTRY (DEVELOPMENT) ACT, 1974 |
| the-oilfields-regulation-and-devel | pass | 16 | 6562 | 6416 | 5 (1318/1242/1131/1420/1303) | 1.0 | - | The Oilfields (Regulation and Development) Act, 1948 |
| the-orphanages-and-other-charitabl | pass | 11 | 4412 | 4412 | 4 (1166/1233/1122/891) | 1.0 | - | THE ORPHANAGES AND OTHER CHARITABLE HOMES (SUPERVISION AND C |
| the-oudh-laws-act-1876.en.pdf | pass | 15 | 6102 | 6102 | 5 (1129/1128/1135/1131/1577) | 1.0 | chunk3_ends_mid_sentence, chunk4_ends_mid_sentence | THE OUDH LAWS ACT, 1876 |
| the-oudh-settled-estates-act-1917. | pass | 10 | 3687 | 3687 | 3 (1159/1144/1383) | 1.0 | chunk1_ends_mid_sentence, chunk2_ends_mid_sentence | THE OUDH SETTLED ESTATES ACT, 1917 |
| the-paramedical-act.en.pdf | review | 86 | 39453 | 14436 | 12 (1182/1245/991/1110/1234/1113/1392/1050…) | - | review, chunk6_ends_mid_sentence, chunk10_ends_mid_sentence | no_title |
| the-parel-investments-and-trading- | pass | 3 | 929 | 929 | 1 (929) | - | - | PRIVATE LIMITED (TAKING OVER OF MANAGEMENT) REPEAL ACT, 2005 |
| the-parliament-prevention-of-disqu | pass | 13 | 4165 | 4165 | 4 (1161/1341/1119/544) | 1.0 | - | THE PARLIAMENT (PREVENTION OF DISQUALIFICATION) ACT, 1959 |
| the-parliamentary-proceedings-prot | review | 2 | 348 | 348 | 1 (348) | - | short(<500), review | THE PARLIAMENTARY PROCEEDINGS (PROTECTION OF PUBLICATION) AC |
| the-parsi-marriage-and-divorce-act | pass | 18 | 7504 | 7005 | 6 (1203/1244/1385/1166/1201/805) | 1.0 | chunk5_ends_mid_sentence | THE PARSI MARRIAGE AND DIVORCE ACT, 1936 |
| the-partition-act-1893.en.pdf | pass | 3 | 1263 | 1263 | 1 (1263) | 1.0 | - | THE PARTITION ACT, 1893 |
| the-passport-entry-into-india-act- | pass | 3 | 914 | 914 | 1 (914) | 1.0 | - | THE PASSPORT (ENTRY INTO INDIA) ACT, 1920 |
| the-passports-act-1967.en.pdf | pass | 10 | 5732 | 5732 | 5 (1106/1398/1184/1166/877) | 1.0 | chunk1_ends_mid_sentence | THE PASSPORTS ACT, 1967 |
| the-patents-act-1970.en.pdf | pass | 72 | 41566 | 41391 | 34 (1103/1289/1267/1433/1111/1296/1043/1277…) | 0.97 | chunk22_ends_mid_sentence, chunk29_ends_mid_sentence, chunk33_ends_mid_sentence | The Patents Act, 1970 |
| the-payment-and-settlement-systems | pass | 17 | 9704 | 9704 | 8 (1470/1317/1111/1070/1052/1287/1377/1014) | 1.0 | chunk0_ends_mid_sentence | THE PAYMENT AND SETTLEMENT SYSTEMS ACT, 2007 |
| the-payment-of-bonus-amendment-act | review | 2 | 434 | 434 | 1 (434) | - | short(<500), review | THE PAYMENT OF BONUS (AMENDMENT) ACT, 2015 |
| the-pension-fund-regulatory-and-de | pass | 28 | 13586 | 13490 | 11 (1331/1421/1221/726/1155/1107/1348/1304…) | 1.0 | chunk3_ends_mid_sentence | 1 The Pension Fund Regulatory and Development Authority Act, |
| the-petroleum-act-1934.en.pdf | pass | 12 | 5257 | 5257 | 5 (1117/1121/1306/1184/529) | 1.0 | - | THE PETROLEUM ACT, 1934 |
| the-petroleum-and-minerals-pipelin | pass | 12 | 5499 | 5499 | 5 (1172/1154/1147/1204/822) | 1.0 | - | 1 The Petroleum and Minerals Pipelines (Acquisition of Right |
| the-petroleum-and-natural-gas-regu | pass | 28 | 13740 | 13658 | 12 (952/1048/1301/1227/1146/1108/1254/1190…) | 1.0 | chunk0_ends_mid_sentence, chunk2_mid_section_start, chunk9_ends_mid_sentence | The Petroleum and Natural Gas Regulatory Board Act, 2006 |
| the-pharmacy-act-1948.en.pdf | pass | 22 | 12530 | 12530 | 10 (1194/1153/1171/1110/1196/1119/1478/1252…) | 1.0 | chunk0_ends_mid_sentence | THE PHARMACY ACT, 1948 |
| the-places-of-worship-special-prov | pass | 6 | 1352 | 1273 | 1 (1273) | 1.0 | - | The Places of Worship (Special Provisions) Act, 1991 |
| the-plantations-labour-act-1951.en | pass | 23 | 9598 | 9392 | 8 (1390/1254/1142/1114/1109/1182/1112/1089) | 0.98 | - | THE PLANTATIONS LABOUR ACT, 1951 |
| the-poisons-act-1919.en.pdf | pass | 4 | 1718 | 1718 | 1 (1717) | 1.0 | - | THE POISONS ACT, 1919 |
| the-police-act-1949.en.pdf | pass | 2 | 616 | 616 | 1 (615) | 1.0 | - | THE POLICE ACT, 1949 |
| the-police-act-1983.en.pdf | pass | 17 | 6261 | 6261 | 6 (1105/1167/1120/1107/1247/502) | 0.2 | missing_sections?, chunk5_ends_mid_sentence | Police Act, 1983 |
| the-police-forces-restriction-of-r | pass | 4 | 1226 | 1226 | 1 (1226) | 1.0 | - | THE POLICE-FORCES (RESTRICTION OF RIGHTS) ACT, 1966 |
| the-pondicherry-administration-act | pass | 5 | 2403 | 2403 | 2 (1274/1129) | 1.0 | - | THE PONDICHERRY (ADMINISTRATION) ACT, 1962 |
| the-pondicherry-alteration-of-name | pass | 3 | 732 | 732 | 1 (732) | 1.0 | - | THE PONDICHERRY (ALTERATION OF NAME) ACT, 2006 |
| the-pondicherry-university-act-198 | pass | 29 | 15847 | 15847 | 13 (920/1052/1111/1395/1213/1113/1284/1179…) | 1.0 | chunk3_ends_mid_sentence | THE PONDICHERRY UNIVERSITY ACT, 1985 |
| the-post-office-act-2023.en.pdf | pass | 7 | 2000 | 2000 | 1 (2000) | 1.0 | chunk0_oversize | The Post Office Act, 2023 |
| the-post-office-cash-certificates- | pass | 3 | 735 | 735 | 1 (735) | 1.0 | - | THE POST OFFICE CASH CERTIFICATES ACT, 1917 |
| the-prasar-bharati-broadcasting-co | pass | 20 | 8578 | 8470 | 7 (1378/1343/1046/1169/1111/1190/1232) | 1.0 | - | 1 The Prasar Bharati (Broadcasting Corporation of India) Act |
| the-pre-conception-and-pre-natal-d | pass | 19 | 8816 | 8701 | 7 (1349/1102/1121/1139/1173/1138/1679) | 1.0 | - | The Pre-conception and Pre-natal Diagnostic Techniques (Proh |
| the-preference-shares-regulation-o | pass | 6 | 2408 | 2408 | 2 (1137/1271) | 1.0 | - | THE PREFERENCE SHARES (REGULATION OF DIVIDENDS) ACT, 1960 |
| the-presidency-small-cause-courts- | pass | 31 | 14068 | 13439 | 12 (1104/1242/1213/1199/1115/1135/1188/1175…) | 1.0 | chunk11_ends_mid_sentence | THE PRESIDENCY SMALL CAUSE COURTS ACT, 1882 |
| the-presidency-towns-insolvency-ac | pass | 42 | 24627 | 24627 | 21 (1236/1299/1377/1124/1465/1198/1218/1174…) | 0.36 | missing_sections?, chunk3_ends_mid_sentence, chunk4_ends_mid_sentence, chunk14_ends_mid_sentence, chunk19_ends_mid_sentence | THE PRESIDENCY-TOWNS INSOLVENCY ACT, 1909 |
| the-president-discharge-of-functio | pass | 5 | 689 | 689 | 1 (688) | - | - | The President (Discharge of Functions) Act, 1969 |
| the-presidential-and-vice-presiden | pass | 36 | 11650 | 11546 | 10 (1187/1157/1108/1272/1214/1164/1269/1133…) | 1.0 | chunk7_ends_mid_sentence, chunk8_ends_mid_sentence, chunk9_ends_mid_sentence | The Presidential and Vice-Presidential Elections Act, 1952 |
| the-presidents-emoluments-and-pens | pass | 6 | 1660 | 1660 | 1 (1660) | 1.0 | - | 1 The President’s Emoluments and Pension Act, 1951 [ ACT NO. |
| the-press-and-registration-of-peri | pass | 11 | 4716 | 4601 | 4 (1178/1102/1125/1196) | 1.0 | chunk3_ends_mid_sentence | THE PRESS AND REGISTRATION OF PERIODICALS ACT, 2023 |
| the-press-council-act-1978.en.pdf | pass | 9 | 4432 | 4432 | 4 (1315/1227/1103/787) | 1.0 | - | THE PRESS COUNCIL ACT, 1978 |
| the-prevention-of-blackmarketing-a | pass | 5 | 2661 | 2661 | 2 (1132/1528) | 1.0 | - | ESSENTIAL COMMODITIES ACT, 1980 |
| the-prevention-of-corruption-act-1 | pass | 20 | 10110 | 10017 | 8 (1224/1190/1322/1418/1207/1004/1230/1422) | 1.0 | chunk3_ends_mid_sentence, chunk6_ends_mid_sentence, chunk7_ends_mid_sentence | The Prevention of Corruption Act, 1988 |
| the-prevention-of-corruption-amend | pass | 8 | 4123 | 4123 | 4 (1266/1161/1151/545) | 1.0 | chunk3_ends_mid_sentence | THE PREVENTION OF CORRUPTION (AMENDMENT) ACT, 2018 |
| the-prevention-of-cruelty-to-anima | pass | 22 | 10696 | 10696 | 9 (1308/973/1116/1430/1161/1192/1203/1122…) | 0.98 | chunk6_ends_mid_sentence | THE PREVENTION OF CRUELTY TO ANIMALS ACT, 1960 |
| the-prevention-of-damage-to-public | pass | 3 | 767 | 767 | 1 (767) | 1.0 | - | THE PREVENTION OF DAMAGE TO PUBLIC PROPERTY ACT, 1984 |
| the-prevention-of-food-adulteratio | review | 17 | 7197 | 6873 | 6 (1524/1158/1086/1108/869/1128) | 0.68 | missing_sections?, review, chunk3_mid_section_start, chunk5_ends_mid_sentence | called the Prevention of Food Adulteration- Act, 1954 |
| the-prevention-of-insults-to-natio | pass | 6 | 1033 | 933 | 1 (933) | - | - | The Prevention of Insults to National Honour Act, 1971 |
| the-prevention-of-money-laundering | pass | 47 | 22932 | 22932 | 19 (1092/1040/1105/1234/1268/1352/1108/1240…) | 1.0 | chunk5_ends_mid_sentence, chunk10_ends_mid_sentence, chunk13_ends_mid_sentence, chunk15_ends_mid_sentence | THE PREVENTION OF MONEY-LAUNDERING ACT, 2002 |
| the-prevention-of-terrorism-repeal | pass | 2 | 587 | 587 | 1 (587) | - | - | THE PREVENTION OF TERRORISM (REPEAL) ACT, 2004 |
| the-prisoners-act-1900.en.pdf | pass | 11 | 4461 | 4461 | 4 (1119/1119/1126/1096) | 1.0 | chunk3_ends_mid_sentence | THE PRISONERS ACT, 1900 |
| the-prisoners-attendance-in-courts | pass | 9 | 2449 | 2370 | 2 (1202/1168) | 1.0 | chunk0_ends_mid_sentence | The Prisoners (Attendance in Courts) Act, 1952 |
| the-private-security-agencies-regu | pass | 12 | 4677 | 4584 | 4 (1303/1366/1139/776) | 1.0 | chunk2_ends_mid_sentence | The Private Security Agencies (Regulation) Act, 2005 |
| the-prize-chits-and-money-circulat | pass | 6 | 3100 | 3100 | 2 (1301/1799) | 1.0 | - | THE PRIZE CHITS AND MONEY CIRCULATION SCHEMES (BANNING) ACT, |
| the-prize-competitions-act-1955.en | pass | 8 | 2847 | 2768 | 3 (1152/1102/514) | 1.0 | - | The Prize Competitions Act, 1952 |
| the-probate-and-administration-act | pass | 44 | 16244 | 16244 | 14 (1104/1167/1153/1188/1116/1171/1228/1144…) | 1.0 | chunk13_ends_mid_sentence | PROBATE AND ADMINISTRATION ACT, 1977. |
| the-probation-of-offenders-act-195 | pass | 6 | 3178 | 3178 | 3 (1100/1270/808) | 1.0 | - | THE PROBATION OF OFFENDERS ACT, 1958 |
| the-prohibition-of-benami-property | pass | 27 | 13634 | 13634 | 11 (1116/1163/1141/1192/1282/1386/1210/1153…) | 1.0 | chunk1_ends_mid_sentence, chunk3_ends_mid_sentence, chunk8_ends_mid_sentence | The Prohibition of Benami Property Transactions Act, 1988 |
| the-prohibition-of-child-marriage- | pass | 10 | 3989 | 3910 | 3 (1228/1438/1243) | 1.0 | - | The Prohibition of Child Marriage Act, 2006 |
| the-prohibition-of-electronic-ciga | pass | 5 | 2125 | 2125 | 2 (1283/842) | 1.0 | - | THE PROHIBITION OF ELECTRONIC CIGARETTES (PRODUCTION, MANUFA |
| the-prohibition-of-employment-as-m | pass | 16 | 7714 | 7714 | 7 (863/1117/1286/1321/1295/1370/460) | 1.0 | chunk1_ends_mid_sentence, chunk6_ends_mid_sentence | REHABILITATION ACT, 2013 |
| the-promotion-and-regulation-of-on | pass | 13 | 4823 | 4823 | 4 (1163/1263/1138/1259) | 1.0 | chunk0_ends_mid_sentence | Gaming Act, 2025 |
| the-protection-of-civil-rights-act | pass | 13 | 5364 | 5283 | 5 (1161/1209/1144/1116/653) | 1.0 | chunk0_ends_mid_sentence, chunk1_ends_mid_sentence | The Protection of Civil Rights Act, 1955 |
| the-protection-of-human-rights-act | pass | 20 | 9243 | 9124 | 8 (1297/1174/1241/1412/1184/1125/1117/573) | 1.0 | - | The Protection of Human Rights Act, 1993 |
| the-protection-of-interests-in-air | pass | 44 | 19632 | 19632 | 17 (1132/1378/1113/1107/1258/1122/1240/1140…) | 1.0 | chunk1_ends_mid_sentence, chunk4_ends_mid_sentence, chunk8_ends_mid_sentence, chunk10_ends_mid_sentence, chunk11_ends_mid_sentence, chunk15_ends_mid_sentence | The Protection of Interests in Aircraft Objects Act, 2025 |
| the-protection-of-plant-varieties- | pass | 34 | 19201 | 19201 | 16 (1310/1428/1214/1278/1209/962/1182/1299…) | 1.0 | chunk8_ends_mid_sentence, chunk10_ends_mid_sentence, chunk13_ends_mid_sentence | emes to be laid before Parliament. 5 THE PROTECTION OF PLANT |
| the-protection-of-women-from-domes | pass | 12 | 6193 | 6193 | 5 (1060/1334/1107/1146/1546) | 1.0 | chunk0_ends_mid_sentence | THE PROTECTION OF WOMEN FROM DOMESTIC VIOLENCE ACT, 2005 |
| the-protection-of-women-from-domes | pass | 12 | 6169 | 6169 | 5 (1039/1334/1107/1145/1544) | 1.0 | chunk0_ends_mid_sentence | THE PROTECTION OF WOMEN FROM DOMESTIC VIOLENCE ACT, 2005 |
| the-provident-funds-act-1925.en (1 | pass | 13 | 5629 | 5448 | 5 (1155/1423/1247/1116/504) | 0.98 | chunk1_ends_mid_sentence | THE PROVIDENT FUNDS ACT, 1925 |
| the-provident-funds-act-1925.en.pd | pass | 13 | 5629 | 5448 | 5 (1155/1423/1247/1116/504) | 0.98 | chunk1_ends_mid_sentence | THE PROVIDENT FUNDS ACT, 1925 |
| the-provincial-insolvency-act-1920 | pass | 28 | 14790 | 14790 | 12 (1195/1209/1307/1218/1188/1145/1136/1119…) | 1.0 | chunk1_ends_mid_sentence, chunk2_ends_mid_sentence, chunk11_ends_mid_sentence | THE PROVINCIAL INSOLVENCY ACT, 1920 |
| the-provincial-small-cause-courts- | pass | 14 | 6901 | 6729 | 6 (1167/1206/1179/1225/1206/744) | 0.17 | missing_sections?, chunk5_ends_mid_sentence | THE PROVINCIAL SMALL CAUSE COURTS ACT, 1887 |
| the-provisional-collection-of-taxe | pass | 2 | 534 | 534 | 1 (534) | 1.0 | - | THE PROVISIONAL COLLECTION OF TAXES ACT, 2023 |
| the-provisions-of-the-panchayats-e | pass | 6 | 1784 | 1784 | 1 (1784) | 1.0 | - | The Provisions of The Panchayats (Extension to the Scheduled |
| the-public-debt-act-1944.en.pdf | pass | 10 | 5835 | 5835 | 5 (1140/1226/1160/1146/1163) | 1.0 | - | THE PUBLIC DEBT ACT, 1944 |
| the-public-employment-requirement- | pass | 3 | 712 | 712 | 1 (712) | 1.0 | - | THE PUBLIC EMPLOYMENT (REQUIREMENT AS TO RESIDENCE) ACT, 195 |
| the-public-examinations-prevention | pass | 11 | 3403 | 3403 | 3 (1253/1101/1047) | 1.0 | chunk1_ends_mid_sentence | THE PUBLIC EXAMINATIONS (PREVENTION OF UNFAIR MEANS) ACT, 20 |
| the-public-financial-institutions- | pass | 4 | 902 | 902 | 1 (902) | 1.0 | - | THE PUBLIC FINANCIAL INSTITUTIONS (OBLIGATION AS TO FIDELITY |
| the-public-liability-insurance-act | pass | 14 | 6006 | 5903 | 5 (1239/1263/1171/1172/1058) | 1.0 | - | The Public Liability Insurance Act, 1991 |
| the-public-money-recovery-act-1987 | reject | 11 | 0 | 0 | 0 () | - | - | needs_ocr,too_short,no_legislative_structure,no_title |
| the-public-premises-eviction-of-un | pass | 16 | 8848 | 8694 | 7 (1149/1237/1202/1224/1314/1125/1441) | 1.0 | - | The Public Premises (Eviction of Unauthorised Occupants) Act |
| the-public-records-act-1993.en.pdf | pass | 9 | 2930 | 2930 | 3 (1118/1131/681) | 1.0 | chunk0_ends_mid_sentence | The Public Records Act, 1993 |
| the-public-sector-iron-and-steel-c | pass | 10 | 4492 | 4492 | 4 (1105/1265/1176/946) | 1.0 | chunk0_ends_mid_sentence | Companies (Restructuring) and Miscellaneous Provisions Act,  |
| the-railway-property-unlawful-poss | pass | 4 | 1909 | 1909 | 1 (1909) | 1.0 | chunk0_oversize | THE RAILWAY PROPERTY (UNLAWFUL POSSESSION) ACT, 1966 |
| the-railway-protection-force-act-1 | pass | 11 | 4767 | 4553 | 4 (1160/1115/1175/1103) | 1.0 | - | THE RAILWAY PROTECTION FORCE ACT, 1957 |
| the-railway-protection-force-act-1 | pass | 11 | 4767 | 4553 | 4 (1160/1115/1175/1103) | 1.0 | - | THE RAILWAY PROTECTION FORCE ACT, 1957 |
| the-railways-act-1989.en.pdf | pass | 65 | 37161 | 37161 | 31 (1105/1103/1374/1171/1268/1319/1145/1358…) | 1.0 | chunk5_ends_mid_sentence, chunk18_ends_mid_sentence, chunk23_ends_mid_sentence | The Railways Act, 1989 |
| the-railways-employment-of-members | pass | 2 | 600 | 600 | 1 (600) | 1.0 | - | THE RAILWAYS (EMPLOYMENT OF MEMBERS OF THE ARMED FORCES) ACT |
| the-rajghat-samadhi-act-1951.en.pd | pass | 7 | 1366 | 1274 | 1 (1274) | 1.0 | - | The Rajghat Samadhi Act, 1951 |
| the-rajiv-gandhi-institute-of-petr | pass | 15 | 5936 | 5936 | 5 (1186/1287/1168/1255/1040) | 1.0 | chunk4_ends_mid_sentence | THE RAJIV GANDHI INSTITUTE OF PETROLEUM TECHNOLOGY ACT, 2007 |
| the-rajiv-gandhi-national-aviation | pass | 18 | 8485 | 8485 | 7 (1118/1552/1100/1190/1329/1128/1068) | 1.0 | chunk1_ends_mid_sentence | THE RAJIV GANDHI NATIONAL AVIATION UNIVERSITY ACT, 2013 |
| the-rajiv-gandhi-national-institut | pass | 15 | 6871 | 6871 | 6 (1136/1271/1253/1122/1163/924) | 1.0 | - | THE RAJIV GANDHI NATIONAL INSTITUTE OF YOUTH DEVELOPMENT ACT |
| the-rajiv-gandhi-proudyogidi-vishw | reject | 2 | 545 | 296 | 0 () | - | - | too_short,administrative_notice,no_title |
| the-rajiv-gandhi-university-act-20 | pass | 32 | 17334 | 17334 | 14 (1454/1098/1222/1408/1210/1260/1180/1314…) | 1.0 | chunk9_ends_mid_sentence | THE RAJIV GANDHI UNIVERSITY ACT, 2006 |
| the-rampur-raza-library-act-1975.e | pass | 10 | 4620 | 4620 | 4 (1153/1124/1179/1164) | 1.0 | - | THE RAMPUR RAZA LIBRARY ACT, 1975 |
| the-rashtriya-raksha-university-ac | pass | 20 | 7697 | 7592 | 6 (1396/1126/1105/1176/1126/1661) | 1.0 | chunk5_ends_mid_sentence | THE RASHTRIYA RAKSHA UNIVERSITY ACT, 2020 |
| the-real-estate-regulation-and-dev | pass | 41 | 22294 | 22215 | 19 (1055/862/1071/1263/1246/1134/1183/1225…) | 1.0 | chunk3_mid_section_start, chunk8_ends_mid_sentence, chunk18_ends_mid_sentence | The Real Estate (Regulation and Development) Act, 2016. |
| the-real-estate-regulation-and-dev | pass | 41 | 22294 | 22215 | 19 (1055/862/1071/1263/1246/1134/1183/1225…) | 1.0 | chunk3_mid_section_start, chunk8_ends_mid_sentence, chunk18_ends_mid_sentence | The Real Estate (Regulation and Development) Act, 2016. |
| the-reciprocity-act-1943.en.pdf | pass | 4 | 1216 | 1216 | 1 (1216) | 1.0 | - | THE RECIPROCITY ACT, 1943 |
| the-recovery-of-debts-and-bankrupt | pass | 24 | 13738 | 13738 | 11 (1111/1149/1342/1017/1235/1484/1430/1142…) | 1.0 | chunk4_ends_mid_sentence | The Recovery of Debts and Bankruptcy Act, 1993 |
| the-recycling-of-ships-act-2019.en | pass | 20 | 9087 | 9006 | 8 (1110/1172/1138/1136/1265/1100/1358/725) | 1.0 | - | The Recycling of Ships Act, 2019 |
| the-regional-centre-for-biotechnol | pass | 15 | 7003 | 7003 | 6 (1441/1190/1107/1135/1379/748) | 1.0 | - | THE REGIONAL CENTRE FOR BIOTECHNOLOGY ACT, 2016 |
| the-regional-rural-banks-act-1976. | pass | 15 | 7566 | 7566 | 6 (1254/1334/1308/1199/1119/1352) | 1.0 | chunk5_ends_mid_sentence | THE REGIONAL RURAL BANKS ACT, 1976 |
| the-registration-act-1908.en.pdf | pass | 64 | 32175 | 32175 | 27 (1127/1150/1107/1235/1120/1265/1129/1112…) | 1.0 | chunk4_ends_mid_sentence, chunk7_ends_mid_sentence, chunk16_ends_mid_sentence, chunk17_ends_mid_sentence, chunk20_ends_mid_sentence, chunk25_mid_section_start, chunk26_mid_section_start, chunk26_ends_mid_sentence | THE REGISTRATION ACT, 1908 |
| the-registration-of-births-and-dea | pass | 9 | 5161 | 5161 | 4 (1231/1185/1114/1631) | 1.0 | - | THE REGISTRATION OF BIRTHS AND DEATHS ACT, 1969 |
| the-registration-of-foreigners-act | pass | 3 | 761 | 761 | 1 (761) | - | - | Foreigners Act, 1939. |
| the-rehabilitation-council-of-indi | pass | 15 | 5911 | 5204 | 4 (1171/1158/1269/1606) | 1.0 | - | The Rehabilitation Council of India Act, 1992 |
| the-rehabilitation-council-of-indi | pass | 15 | 5911 | 5204 | 4 (1171/1158/1269/1606) | 1.0 | - | The Rehabilitation Council of India Act, 1992 |
| the-rehabilitation-finance-adminis | pass | 7 | 3508 | 3508 | 3 (1157/1266/1084) | 1.0 | chunk1_ends_mid_sentence | THE REHABILITATION FINANCE ADMINISTRATION ACT, 1948 |
| the-religious-institutions-prevent | pass | 7 | 1830 | 1750 | 1 (1749) | 1.0 | - | 1 The Religious Institutions (Prevention of Misuse) Act, 198 |
| the-religious-societies-act-1880.e | pass | 4 | 1387 | 1387 | 1 (1387) | 1.0 | - | THE RELIGIOUS SOCIETIES ACT, 1880 |
| the-remittances-of-foreign-exchang | pass | 7 | 1929 | 1929 | 1 (1929) | 1.0 | chunk0_oversize | EXCHANGE BONDS (IMMUNITIES AND EXEMPTIONS) ACT, 1991 |
| the-repatriation-of-prisoners-act- | pass | 5 | 2834 | 2834 | 2 (1132/1702) | 1.0 | - | THE REPATRIATION OF PRISONERS ACT, 2003 |
| the-repealing-and-amending-act-201 | pass | 5 | 821 | 821 | 1 (821) | - | - | THE REPEALING AND AMENDING ACT, 2015 |
| the-repealing-and-amending-act-201 | pass | 15 | 4198 | 4198 | 4 (964/1092/1095/1047) | - | chunk0_ends_mid_sentence, chunk2_mid_section_start, chunk3_mid_section_start | THE REPEALING AND AMENDING ACT, 2016 |
| the-repealing-and-amending-act-201 | pass | 6 | 1807 | 1807 | 1 (1807) | - | chunk0_oversize | THE REPEALING AND AMENDING ACT, 2017 |
| the-repealing-and-amending-act-201 | pass | 5 | 1045 | 1045 | 1 (1045) | - | - | THE REPEALING AND AMENDING ACT, 2019 |
| the-repealing-and-amending-act-202 | pass | 7 | 1087 | 1087 | 1 (1087) | - | - | THE REPEALING AND AMENDING ACT, 2023 |
| the-repealing-and-amending-act-202 | pass | 10 | 1629 | 1629 | 1 (1629) | - | - | The Repealing and Amending Act, 2025 |
| the-repealing-and-amending-second- | pass | 7 | 1653 | 1653 | 1 (1653) | - | - | THE REPEALING AND AMENDING (SECOND) ACT, 2015 |
| the-repealing-and-amending-second- | pass | 9 | 1860 | 1729 | 1 (1729) | - | - | THE REPEALING AND AMENDING (SECOND) ACT, 2017 |
| the-representation-of-the-people-a | pass | 33 | 13604 | 11844 | 10 (1106/1149/1307/1144/1176/1103/1457/1110…) | 1.0 | chunk1_ends_mid_sentence, chunk2_ends_mid_sentence, chunk3_ends_mid_sentence, chunk9_ends_mid_sentence | The Representation of the People Act, 1950 |
| the-representation-of-the-people-a | pass | 70 | 40859 | 40749 | 34 (1101/1109/1200/1170/1284/1118/1110/1149…) | 0.89 | missing_sections?, chunk2_ends_mid_sentence, chunk7_ends_mid_sentence, chunk25_ends_mid_sentence | The Representation of the People Act, 1951 |
| the-requisitioning-and-acquisition | pass | 14 | 7323 | 7323 | 6 (1224/1149/1206/1141/1058/1545) | 1.0 | chunk1_ends_mid_sentence | THE REQUISITIONING AND ACQUISITION OF IMMOVABLE PROPERTY ACT |
| the-reserve-and-auxiliary-air-forc | pass | 13 | 5240 | 4976 | 4 (1243/1180/1134/1419) | 0.81 | missing_sections?, chunk0_ends_mid_sentence | The Reserve and Auxiliary Air Forces Act, 1952 |
| the-reserve-bank-of-india-act-1934 | pass | 89 | 48554 | 40152 | 33 (1188/1321/1394/1100/1125/1362/1466/1204…) | 0.98 | chunk0_ends_mid_sentence, chunk5_ends_mid_sentence, chunk6_ends_mid_sentence, chunk9_ends_mid_sentence, chunk11_ends_mid_sentence, chunk20_mid_section_start, chunk22_ends_mid_sentence, chunk30_ends_mid_sentence, chunk32_ends_mid_sentence | THE RESERVE BANK OF INDIA ACT, 1934 |
| the-reserve-bank-transfer-to-publi | pass | 3 | 948 | 948 | 1 (948) | 1.0 | - | 7. [Repealed.] THE SCHEDULE [Repealed.] 2 THE RESERVE BANK ( |
| the-revenue-recovery-act-1890.en.p | pass | 9 | 3799 | 3799 | 3 (1193/1301/1304) | 1.0 | chunk0_ends_mid_sentence, chunk2_ends_mid_sentence | THE REVENUE RECOVERY ACT, 1890 |
| the-richardson-and-cruddas-limited | pass | 13 | 6278 | 6278 | 5 (1357/1163/1413/1178/1167) | 1.0 | - | THE RICHARDSON AND CRUDDAS LIMITED (ACQUISITION AND TRANSFER |
| the-right-of-children-to-free-and- | pass | 17 | 7483 | 7483 | 6 (1260/1276/1190/1139/1103/1514) | 1.0 | - | THE RIGHT OF CHILDREN TO FREE AND COMPULSORY EDUCATION ACT,  |
| the-right-to-information-act-2005. | pass | 25 | 11065 | 10717 | 9 (1186/1330/1106/1474/1135/1092/1114/1281…) | 1.0 | chunk8_ends_mid_sentence | The Right to Information Act, 2005 |
| the-right-to-information.en (1).pd | pass | 22 | 10819 | 10576 | 9 (1170/1330/1186/1453/1165/1091/1114/1281…) | 1.0 | - | THE RIGHT TO INFORMATION ACT, 2005 |
| the-right-to-information.en.pdf | pass | 22 | 10819 | 10576 | 9 (1170/1330/1186/1453/1165/1091/1114/1281…) | 1.0 | - | THE RIGHT TO INFORMATION ACT, 2005 |
| the-rights-of-persons-with-disabil | pass | 36 | 17783 | 17629 | 15 (826/1143/1126/1348/1259/1123/1132/1137…) | 1.0 | - | THE RIGHTS OF PERSONS WITH DISABILITIES ACT, 2016 |
| the-river-boards-act-1956.en.pdf | pass | 8 | 3692 | 3692 | 3 (1202/1107/1383) | 1.0 | - | THE RIVER BOARDS ACT, 1956 |
| the-road-transport-corporations-ac | pass | 24 | 11998 | 11838 | 10 (1272/1221/1122/1272/1170/1143/1175/1290…) | 1.0 | chunk8_ends_mid_sentence | The Road Transport Corporations Act, 1950 |
| the-rojgar-karyalay-riktiyon-ki-an | reject | 5 | 1534 | 0 | 0 () | - | - | garbled_text,no_legislative_structure,no_title |
| the-rubber-act-1947.en.pdf | pass | 14 | 7758 | 7758 | 7 (1168/1190/1236/1103/1135/1101/823) | 1.0 | chunk1_ends_mid_sentence, chunk2_ends_mid_sentence | THE RUBBER ACT, 1947 |
| the-saarc-convention-suppression-o | pass | 9 | 2326 | 2326 | 2 (1360/966) | 1.0 | chunk0_ends_mid_sentence | THE SAARC CONVENTION (SUPPRESSION OF TERRORISM) ACT, 1993 |
| the-salar-jung-museum-act-1961.en. | pass | 10 | 4208 | 4208 | 4 (1259/1169/1101/679) | 1.0 | - | THE SALAR JUNG MUSEUM ACT, 1961 |
| the-salaries-and-allowances-of-min | pass | 7 | 1776 | 1776 | 1 (1776) | 1.0 | - | The Salaries and Allowances of Ministers Act, 1952 |
| the-salaries-and-allowances-of-off | pass | 7 | 2514 | 2514 | 2 (1302/1212) | 1.0 | - | 1 The Salaries and Allowances of Officers of Parliament Act, |
| the-salary-allowances-and-pension- | pass | 18 | 9387 | 9387 | 8 (1086/1289/1416/1457/1231/998/1301/609) | 1.0 | chunk1_ends_mid_sentence | Parliament Act, 1954 |
| the-salary-and-allowances-of-leade | pass | 4 | 1894 | 1894 | 1 (1894) | 1.0 | chunk0_oversize | Leaders of Opposition in Parliament Act, 1977. |
| the-sale-of-goods-act-1930.en.pdf | pass | 16 | 8754 | 8754 | 8 (1167/1155/1120/1145/1111/1175/1141/740) | 0.98 | chunk5_ends_mid_sentence, chunk7_ends_mid_sentence | THE SALE OF GOODS ACT, 1930 |
| the-sales-promotion-employees-cond | pass | 6 | 2032 | 2032 | 1 (1979) | 1.0 | chunk0_oversize | Republic of India as follows: — 1. (1) This Act may be calle |
| the-samrat-ashok-technological-ins | review | 17 | 5984 | 3996 | 3 (1131/1203/1661) | 0.71 | missing_sections?, review, chunk1_ends_mid_sentence | no_title |
| the-sashastra-seema-bal-act-2007.e | pass | 36 | 22240 | 22240 | 20 (1105/1149/1232/1206/1131/1225/1156/1105…) | 1.0 | chunk8_ends_mid_sentence, chunk18_ends_mid_sentence, chunk19_ends_mid_sentence | THE SASHASTRA SEEMA BAL ACT, 2007 |
| the-scheduled-areas-assimilation-o | pass | 7 | 1670 | 1670 | 1 (1670) | 1.0 | - | The Scheduled Areas (Assimilation of Laws) Act, 1951 |
| the-scheduled-areas-assimilation-o | pass | 7 | 1248 | 1182 | 1 (1182) | 1.0 | - | The Scheduled Areas (Assimilation of Laws) Act, 1953 |
| the-scheduled-castes-and-the-sched | pass | 20 | 8571 | 8453 | 7 (1168/1255/1174/1210/1443/1203/1000) | 1.0 | chunk2_mid_section_start, chunk6_ends_mid_sentence | 1 The Scheduled Castes and the Scheduled Tribes (Prevention  |
| the-scheduled-castes-and-the-sched | review | 12 | 4949 | 4733 | 4 (578/1091/1330/1730) | 0.77 | missing_sections?, review, chunk2_mid_section_start, chunk2_ends_mid_sentence | Scavengers and their Rehabilitation Act, 2013 |
| the-school-of-planning-and-archite | pass | 16 | 7235 | 7235 | 6 (1246/1286/1111/1267/1258/1064) | 1.0 | - | THE SCHOOL OF PLANNING AND ARCHITECTURE ACT, 2014 |
| the-seamens-provident-fund-act-196 | pass | 9 | 4709 | 4709 | 4 (1193/1252/1185/1079) | 1.0 | - | Scheme to be laid before Houses of Parliament. THE SCHEDULE. |
| the-seaward-artillery-practice-act | pass | 4 | 1734 | 1734 | 1 (1734) | 1.0 | - | THE SEAWARD ARTILLERY PRACTICE ACT, 1949 |
| the-securities-and-exchange-board- | pass | 37 | 20808 | 20808 | 18 (1107/1211/995/1280/1195/1187/1111/1100…) | 1.0 | chunk0_ends_mid_sentence, chunk3_ends_mid_sentence, chunk4_ends_mid_sentence, chunk11_ends_mid_sentence, chunk17_ends_mid_sentence | The Securities and Exchange Board of India Act, 1992 |
| the-securities-contracts-regulatio | pass | 37 | 21731 | 21731 | 18 (1337/1341/1354/1241/1420/1280/1217/1098…) | 1.0 | chunk0_ends_mid_sentence, chunk2_ends_mid_sentence, chunk10_ends_mid_sentence | The Securities Contracts (Regulation) Act, 1956 |
| the-securitisation-and-reconstruct | pass | 38 | 20265 | 20265 | 17 (1363/1071/1095/1110/1226/1104/1321/1296…) | 1.0 | chunk7_ends_mid_sentence, chunk8_ends_mid_sentence, chunk10_ends_mid_sentence | ENFORCEMENT OF SECURITY INTEREST ACT, 2002 |
| the-seeds-act-1966.en.pdf | pass | 9 | 4821 | 4821 | 4 (1110/1177/1113/1421) | 1.0 | - | THE SEEDS ACT, 1966 |
| the-semiconductor-integrated-circu | pass | 33 | 15307 | 15307 | 13 (1189/1217/1082/1104/1282/1108/1150/1318…) | 1.0 | chunk0_ends_mid_sentence, chunk12_ends_mid_sentence | Layout-Design Act, 2000 |
| the-sexual-harassment-of-women-at- | pass | 14 | 6358 | 6358 | 5 (1377/1134/1136/1389/1320) | 1.0 | - | ies. 3 THE SEXUAL HARASSMENT OF WOMEN AT WORKPLACE (PREVENTI |
| the-shillong-rifle-range-and-umlon | pass | 9 | 2195 | 2129 | 2 (1459/668) | - | chunk1_mid_section_start | The Shillong (Rifle Range and Umlong) Controlments assimilat |
| the-shri-govindaji-temple-act-1972 | pass | 14 | 4305 | 4305 | 4 (1179/1100/1312/699) | 0.72 | missing_sections?, chunk1_ends_mid_sentence, chunk3_ends_mid_sentence | Shri Govindaji Temple ‘31; Act, 1972 |
| the-shri-govindaji-temple-second-a | reject | 1 | 116 | 116 | 0 () | - | - | Temple Act, 1972 |
| the-sick-industrial-companies-spec | pass | 4 | 1953 | 1953 | 1 (1953) | 1.0 | chunk0_oversize | THE SICK INDUSTRIAL COMPANIES (SPECIAL PROVISIONS) REPEAL AC |
| the-sick-textile-undertakings-nati | pass | 22 | 11755 | 9806 | 8 (1213/1107/1263/1430/1134/1166/1279/1214) | 1.0 | - | THE SICK TEXTILE UNDERTAKINGS (NATIONALISATION) ACT, 1974 |
| the-sikh-gurdwaras-supplementary-a | review | 2 | 334 | 334 | 1 (334) | 0.11 | short(<500), missing_sections?, review | THE SIKH GURDWARAS (SUPPLEMENTARY) ACT, 1925 |
| the-sikh-gurdwaras-supplementary-a | review | 2 | 334 | 334 | 1 (334) | 0.11 | short(<500), missing_sections?, review | THE SIKH GURDWARAS (SUPPLEMENTARY) ACT, 1925 |
| the-singur-land-rehabilitation-and | review | 278 | 123461 | 1260 | 1 (1260) | 0.89 | missing_sections?, review | The Singur Land Rehabilitation and Development Act, 2011. |
| the-sir-dinshaw-manockjee-petit-ac | pass | 7 | 5112 | 5112 | 4 (1126/1158/1446/1379) | 1.0 | - | THE SIR DINSHAW MANOCKJEE PETIT ACT, 1893 |
| the-sir-jamsetjee-jejeebhoy-barone | pass | 13 | 9406 | 9406 | 7 (1570/1378/1132/1262/1211/1404/1447) | 1.0 | chunk1_mid_section_start, chunk3_ends_mid_sentence | THE SIR JAMSETJEE JEJEEBHOY BARONETCY ACT, 1915 |
| the-slum-areas-improvement-and-cle | pass | 17 | 9444 | 9444 | 8 (1258/1260/1136/1035/1384/1157/1200/1014) | 1.0 | chunk4_ends_mid_sentence | THE SLUM AREAS (IMPROVEMENT AND CLEARANCE) ACT, 1956 |
| the-small-industries-development-b | pass | 33 | 16066 | 15685 | 13 (1158/1269/1455/965/1126/1187/1181/1246…) | 1.0 | chunk0_ends_mid_sentence | The Small Industries Development Bank of India Act, 1989 |
| the-smugglers-and-foreign-exchange | pass | 10 | 5799 | 5799 | 5 (1467/1185/1457/1180/508) | 1.0 | chunk0_ends_mid_sentence | Exchange Manipulators (Forfeiture of Property) Act, 1976. |
| the-south-asian-university-act-200 | pass | 12 | 5381 | 5381 | 5 (1187/1143/1325/1152/573) | 1.0 | chunk0_ends_mid_sentence, chunk3_ends_mid_sentence | THE SOUTH ASIAN UNIVERSITY ACT, 2008 |
| the-special-court-trial-of-offence | pass | 9 | 3273 | 3165 | 3 (1140/1193/832) | 1.0 | - | The Special Court (Trial of Offences Relating to Transaction |
| the-special-criminal-courts-jurisd | pass | 6 | 741 | 581 | 1 (581) | 1.0 | - | The Special Criminal Courts (Jurisdiction) Act, 1950 |
| the-special-economic-zones-act-200 | pass | 35 | 18805 | 18805 | 17 (633/1138/1172/1236/1382/1190/1254/1079…) | 1.0 | chunk7_ends_mid_sentence, chunk14_mid_section_start, chunk15_mid_section_start, chunk16_mid_section_start | THE SPECIAL ECONOMIC ZONES ACT, 2005 |
| the-special-marriage-act-1954.en.p | pass | 30 | 11726 | 11402 | 10 (1152/1181/1143/1025/1102/1176/1108/1284…) | 1.0 | - | The Special Marriage Act, 1954 |
| the-special-protection-group-act-1 | pass | 8 | 2685 | 2558 | 2 (1119/1439) | 1.0 | chunk1_ends_mid_sentence | The Special Protection Group Act, 1988 |
| the-specific-relief-act-1963.en.pd | pass | 17 | 8033 | 7831 | 7 (1160/1223/1094/1156/1447/1168/580) | 1.0 | chunk5_ends_mid_sentence | THE SPECIFIC RELIEF ACT, 1963 |
| the-specified-bank-notes-cessation | pass | 4 | 1709 | 1709 | 1 (1709) | 1.0 | - | THE SPECIFIED BANK NOTES (CESSATION OF LIABILITIES) ACT, 201 |
| the-spices-board-act-1986.en.pdf | pass | 14 | 6421 | 6270 | 5 (1241/1246/1262/1244/1277) | 1.0 | - | THE SPICES BOARD ACT, 1986 |
| the-sports-broadcasting-signals-ma | pass | 5 | 1968 | 1968 | 1 (1967) | 1.0 | chunk0_oversize | THE SPORTS BROADCASTING SIGNALS (MANDATORY SHARING WITH PRAS |
| the-sree-chitra-tirunal-institute- | pass | 9 | 4447 | 4447 | 4 (1143/1146/1125/1033) | 1.0 | - | TECHNOLOGY, TRIVANDRUM, ACT, 1980 |
| the-sree-pandaravaka-lands-vesting | review | 2 | 268 | 268 | 1 (267) | - | short(<500), review | THE SREE PANDARA VAKA LANDS (VESTING ANO ENFRANCHISEMENT) AM |
| the-standards-of-weights-and-measu | pass | 16 | 6707 | 6707 | 5 (1149/1333/1345/1359/1517) | 0.9 | chunk0_ends_mid_sentence, chunk1_ends_mid_sentence, chunk2_ends_mid_sentence, chunk3_ends_mid_sentence | The Standards of Weights and Measures (Enforcement) Act, 198 |
| the-state-armed-police-forces-exte | pass | 6 | 708 | 613 | 1 (613) | 1.0 | - | The State Armed Police (Extension of Laws) Act, 1952 |
| the-state-associated-banks-miscell | pass | 3 | 784 | 784 | 1 (784) | 1.0 | - | THE STATE-ASSOCIATED BANKS (MISCELLANEOUS PROVISIONS) ACT, 1 |
| the-state-bank-of-india-act-1955.e | pass | 36 | 20260 | 20260 | 17 (1227/1160/1459/1361/1120/1174/1460/1159…) | 1.0 | chunk6_ends_mid_sentence, chunk7_ends_mid_sentence, chunk9_ends_mid_sentence, chunk10_ends_mid_sentence, chunk11_ends_mid_sentence | The State Bank of India Act, 1955 |
| the-state-bank-of-sikkim-acquisiti | pass | 8 | 4032 | 4032 | 4 (1122/868/1209/833) | 1.0 | chunk1_ends_mid_sentence, chunk3_ends_mid_sentence | MISCELLANEOUS PROVISIONS ACT, 1982 |
| the-state-emblem-of-india-prohibit | pass | 7 | 1563 | 1563 | 1 (1562) | 1.0 | - | THE STATE EMBLEM OF INDIA (PROHIBITION OF IMPROPER USE) ACT, |
| the-state-financial-corporations-a | pass | 36 | 20246 | 20246 | 17 (1151/1105/1287/878/1173/1164/1167/1342…) | 1.0 | chunk4_ends_mid_sentence | The State Financial Corporations Act, 1951 |
| the-state-govt-helicopter-aeroplan | reject | 2 | 532 | 0 | 0 () | - | - | garbled_text,no_title |
| the-state-govt-helicopter-aeroplan | reject | 2 | 532 | 0 | 0 () | - | - | garbled_text,no_title |
| the-states-reorganisation-act-1956 | pass | 51 | 27010 | 26315 | 22 (1411/1150/1102/1126/1122/1235/1132/1228…) | 1.0 | chunk6_ends_mid_sentence, chunk11_ends_mid_sentence | THE STATES REORGANISATION ACT, 1956 |
| the-street-vendors-protection-of-l | pass | 15 | 6905 | 6706 | 6 (1154/1147/1349/967/835/1253) | 1.0 | chunk0_ends_mid_sentence | THE STREET VENDORS (PROTECTION OF LIVELIHOOD AND REGULATION  |
| the-sugar-development-fund-act-198 | pass | 3 | 1118 | 1118 | 1 (1118) | 1.0 | - | THE SUGAR DEVELOPMENT FUND ACT, 1982 |
| the-sugar-export-promotion-act-195 | pass | 8 | 2309 | 2215 | 2 (1141/1074) | 1.0 | chunk0_ends_mid_sentence | The Sugar Export Promotion Act, 1958 |
| the-suits-valuation-act-1887.en.pd | pass | 4 | 1716 | 1716 | 1 (1716) | 1.0 | - | THE SUITS VALUATION ACT, 1887 |
| the-super-clays-and-minerals-minin | pass | 16 | 6000 | 5178 | 4 (1451/1303/1141/1249) | 0.75 | missing_sections?, chunk0_ends_mid_sentence, chunk1_ends_mid_sentence, chunk3_ends_mid_sentence | ACT, 1983 (ACT 3 of 1984) |
| the-suppression-of-unlawful-acts-a | pass | 6 | 2480 | 2480 | 2 (1343/1137) | 1.0 | - | SAFETY OF CIVIL AVIATION ACT, 1982 |
| the-suppression-of-unlawful-acts-a | pass | 6 | 3036 | 3036 | 3 (800/1134/1102) | 1.0 | chunk0_ends_mid_sentence, chunk2_ends_mid_sentence | NAVIGATION AND FIXED PLATFORMS ON CONTINENTAL SHELF ACT, 200 |
| the-supreme-court-enlargement-of-c | pass | 5 | 976 | 889 | 1 (889) | - | - | The Supreme Court (Enlargement of Criminal Appellate Jurisdi |
| the-supreme-court-judges-salaries- | pass | 15 | 6331 | 6331 | 6 (1105/1104/1199/1104/1113/706) | 1.0 | chunk1_ends_mid_sentence, chunk2_ends_mid_sentence | PRELIMINARY Service)] Act, 1958. |
| the-supreme-court-number-of-judges | review | 2 | 136 | 136 | 1 (136) | - | short(<500), review | THE SUPREME COURT (NUMBER OF JUDGES) ACT, 1956 |
| the-surrogacy-regulation-act-2021. | pass | 24 | 10400 | 10400 | 9 (878/1137/1118/1177/1201/1129/1195/1478…) | 1.0 | chunk0_ends_mid_sentence, chunk2_ends_mid_sentence | The Surrogacy (Regulation) Act, 2021 |
| the-swadeshi-cotton-mills-company- | pass | 13 | 6524 | 6524 | 6 (1111/1139/1251/1173/1195/655) | 1.0 | - | THE SWADESHI COTTON MILLS COMPANY LIMITED (ACQUISITION AND T |
| the-sylhet-tenancy-amendment-act-1 | pass | 5 | 1426 | 1426 | 1 (1416) | 0.03 | missing_sections? | Act further to amend the Sylhet Tenancy Act, 1936. |
| the-taxation-laws-continuation-and | pass | 4 | 1386 | 1386 | 1 (1385) | 1.0 | - | THE TAXATION LAWS (CONTINUATION AND VALIDATION OF RECOVERY P |
| the-tea-act-1953.en.pdf | pass | 29 | 14518 | 14518 | 12 (1205/1105/1468/1072/1281/1334/1357/1338…) | 1.0 | - | The Tea Act, 1953 |
| the-technology-development-board-a | pass | 10 | 3359 | 3359 | 3 (1177/1352/827) | 1.0 | - | The Technology Development Board Act, 1995 |
| the-telecom-regulatory-authority-o | pass | 21 | 10623 | 10489 | 9 (1345/1181/1187/1170/1170/1349/1427/1131…) | 1.0 | - | The Telecom Regulatory Authority of India Act, 1997 |
| the-telecommunications-act-2023.en | pass | 28 | 11909 | 11909 | 11 (1238/1112/1210/1347/1120/1108/1173/527…) | 1.0 | chunk1_ends_mid_sentence | THE TELECOMMUNICATIONS ACT, 2023 |
| the-telegraph-wires-unlawful-posse | pass | 4 | 1654 | 1654 | 1 (1654) | 1.0 | - | THE TELEGRAPH WIRES (UNLAWFUL POSSESSION) ACT, 1950 |
| the-tenancy-and-agricultural-lands | pass | 55 | 17222 | 17222 | 15 (1100/1246/919/1269/1200/1192/1396/786…) | 0.53 | missing_sections?, chunk0_ends_mid_sentence, chunk2_ends_mid_sentence, chunk5_ends_mid_sentence, chunk6_ends_mid_sentence, chunk7_ends_mid_sentence, chunk8_ends_mid_sentence, chunk10_mid_section_start, chunk11_mid_section_start, chunk13_ends_mid_sentence | mended by— 1955 13 | The Pepsy Tenancy and| Pepsu Act No. 27 |
| the-territorial-army-act-1948.en.p | pass | 7 | 3436 | 3436 | 3 (1280/1150/1006) | 1.0 | - | THE TERRITORIAL ARMY ACT, 1948 |
| the-territorial-waters-continental | pass | 7 | 3550 | 3550 | 3 (914/1320/1314) | 1.0 | - | Shelf, Exclusive Economic Zone and Other Maritime Zones Act, |
| the-terrorist-affected-areas-speci | pass | 9 | 4668 | 4668 | 4 (1238/1140/1331/958) | 1.0 | - | THE TERRORIST AFFECTED AREAS (SPECIAL COURTS) ACT, 1984 |
| the-textile-undertakings-nationali | pass | 19 | 9179 | 8863 | 7 (1407/1283/1146/1459/1420/1105/1043) | 1.0 | - | The Textile Undertakings (Nationalisation) Act, 1995 |
| the-textiles-committee-act-1963.en | pass | 10 | 5256 | 5256 | 4 (1208/1165/1150/1733) | 1.0 | - | THE TEXTILES COMMITTEE ACT, 1963 |
| the-tezpur-university-act-1993.en. | pass | 33 | 15852 | 15852 | 13 (1098/1430/1322/1212/1339/1247/1497/1162…) | 1.0 | chunk1_ends_mid_sentence, chunk4_ends_mid_sentence, chunk5_ends_mid_sentence, chunk6_ends_mid_sentence, chunk7_ends_mid_sentence, chunk8_ends_mid_sentence, chunk9_ends_mid_sentence, chunk10_ends_mid_sentence, chunk11_ends_mid_sentence | The Tezpur University Act, 1993 |
| the-tobacco-board-act-1975.en.pdf | pass | 14 | 7230 | 7230 | 6 (1220/1279/1235/1168/1182/1146) | 1.0 | chunk2_ends_mid_sentence | THE TOBACCO BOARD ACT, 1975 |
| the-trade-marks-act-1999.en.pdf | pass | 56 | 33011 | 32899 | 27 (1103/1314/1133/1157/1109/1237/1157/1494…) | 1.0 | chunk1_ends_mid_sentence, chunk25_ends_mid_sentence | The Trade Marks Act, 1999 |
| the-trade-unions-act-1926.en.pdf | pass | 15 | 6046 | 6046 | 5 (1205/1167/1136/1226/1312) | 1.0 | - | THE TRADE UNIONS ACT, 1926 |
| the-trade-unions-act-central-act.e | pass | 12 | 6000 | 6000 | 5 (1218/1271/1111/1127/1273) | 1.0 | - | THE TRADE UNIONS ACT, 1926 |
| the-transfer-of-prisoners-act-1950 | pass | 5 | 627 | 627 | 1 (627) | - | - | The Transfer of Prisoners Act, 1950 |
| the-transfer-of-property-act-1882. | pass | 46 | 27331 | 27147 | 22 (1233/1109/1104/1120/1199/1284/1161/1215…) | 0.44 | missing_sections?, chunk5_ends_mid_sentence, chunk9_ends_mid_sentence, chunk10_ends_mid_sentence, chunk16_ends_mid_sentence, chunk21_ends_mid_sentence | THE TRANSFER OF PROPERTY ACT, 1882 |
| the-transgender-persons-protection | pass | 13 | 4848 | 4608 | 4 (1247/1165/1100/1096) | 0.96 | - | The Transgender Persons (Protection of Rights) Act, 2019 |
| the-transplantation-of-human-organ | pass | 16 | 8766 | 8766 | 7 (1373/1190/1467/1100/1104/1150/1382) | 1.0 | chunk3_ends_mid_sentence | THE TRANSPLANTATION OF HUMAN ORGANS AND TISSUES ACT, 1994 |
| the-tribhuvan-sahkari-university-a | pass | 25 | 10491 | 10491 | 9 (1301/1172/1237/1107/1156/1356/1116/1109…) | 1.0 | - | 1 The “Tribhuvan” Sahkari University Act, 2025 ( ACT NO. 11  |
| the-tribunals-reforms-act-2026.en. | pass | 19 | 7007 | 7007 | 6 (1138/1383/1330/1248/1147/758) | 1.0 | chunk0_ends_mid_sentence, chunk5_ends_mid_sentence | The Tribunals Reforms Act, 2026 |
| the-tyre-corporation-of-india-limi | pass | 3 | 767 | 767 | 1 (767) | 1.0 | - | BE it enacted by Parliament in the Fifty-eighth Year of the  |
| the-unified-waqf-management-empowe | pass | 57 | 33376 | 33287 | 27 (1154/1057/1160/1138/1303/1341/1178/1286…) | 1.0 | chunk0_ends_mid_sentence, chunk2_ends_mid_sentence, chunk5_ends_mid_sentence, chunk8_ends_mid_sentence, chunk11_ends_mid_sentence, chunk12_ends_mid_sentence | 1 The Unified Waqf Management, Empowerment, Efficiency and D |
| the-union-duties-of-excise-distrib | pass | 4 | 1152 | 855 | 1 (854) | 1.0 | - | THE UNION DUTIES OF EXCISE (DISTRIBUTION) ACT, 1979 |
| the-union-territories-direct-elect | review | 2 | 430 | 430 | 1 (429) | 1.0 | short(<500), review | BE it enacted by Parliament in the Sixteenth Year of the Rep |
| the-union-territories-laws-act-195 | pass | 7 | 1694 | 1602 | 1 (1602) | 1.0 | - | The Union Territories (Laws) Act, 1950 |
| the-union-territories-separation-o | pass | 28 | 11190 | 11190 | 10 (1217/1137/1116/1200/1154/1148/1161/565…) | 1.0 | chunk4_ends_mid_sentence, chunk9_mid_section_start | The Union Territories (Separation of Judicial and Executive  |
| the-union-territories-stamp-and-co | pass | 2 | 720 | 720 | 1 (720) | 1.0 | - | THE UNION TERRITORIES (STAMP AND COURT-FEES LAWS) ACT, 1961 |
| the-union-territory-goods-and-serv | pass | 19 | 9277 | 9100 | 8 (1241/1293/1131/1267/691/1395/1102/976) | 1.0 | chunk5_ends_mid_sentence | The Union Territory Goods and Services Tax Act, 2017 |
| the-unit-trust-of-india-transfer-o | pass | 17 | 7138 | 6939 | 6 (1133/1115/1325/1154/1111/1099) | 1.0 | - | 1 The Unit Trust of India (Transfer of Undertaking and Repea |
| the-united-nations-privileges-and- | pass | 6 | 2826 | 2826 | 3 (598/1055/1173) | - | chunk2_mid_section_start | THE UNITED NATIONS (PRIVILEGES AND IMMUNITIES) ACT, 1947 |
| the-united-nations-security-counci | review | 2 | 225 | 225 | 1 (225) | - | short(<500), review | THE UNITED NATIONS (SECURITY COUNCIL) ACT, 1947 |
| the-university-grants-commission-a | pass | 11 | 5550 | 5550 | 5 (1171/1214/1167/1344/654) | 1.0 | - | THE UNIVERSITY GRANTS COMMISSION ACT, 1956 |
| the-university-of-allahabad-act-20 | pass | 32 | 17797 | 17797 | 15 (1349/969/1261/1256/1166/1223/1180/1381…) | 1.0 | chunk14_ends_mid_sentence | THE UNIVERSITY OF ALLAHABAD ACT, 2005 |
| the-university-of-hyderabad-act-19 | pass | 27 | 13650 | 13650 | 11 (1390/1122/1461/1101/1100/1050/1188/1185…) | 1.0 | chunk2_ends_mid_sentence, chunk4_ends_mid_sentence | THE UNIVERSITY OF HYDERABAD ACT, 1974 |
| the-unlawful-activities-prevention | pass | 32 | 16015 | 14167 | 12 (1465/1140/1066/1186/1175/1272/1111/1189…) | 1.0 | - | THE UNLAWFUL ACTIVITIES (PREVENTION) ACT, 1967 |
| the-unorganised-workers-social-sec | pass | 10 | 3241 | 3013 | 3 (1307/1135/571) | 1.0 | chunk2_ends_mid_sentence | Social Security Act, 2008. |
| the-urban-land-ceiling-and-regulat | pass | 6 | 1214 | 1214 | 1 (1214) | 1.0 | - | THE URBAN LAND (CEILING AND REGULATION) REPEAL ACT, 1999 |
| the-usurious-loans-act-1918.en.pdf | pass | 3 | 1273 | 1273 | 1 (1273) | - | - | THE USURIOUS LOANS ACT, 1918 |
| the-uttaranchal-alteration-of-name | pass | 2 | 581 | 581 | 1 (581) | 1.0 | - | THE UTTARANCHAL (ALTERATION OF NAME) ACT, 2006 |
| the-van-sanrakshan-evam-samvardhan | pass | 5 | 2017 | 2017 | 2 (1117/900) | 1.0 | - | 4. Power to make rules. 5. Repeal and saving. 2 THE VAN (SAN |
| the-vice-president-s-pension-act-1 | pass | 6 | 1529 | 1417 | 1 (1417) | 1.0 | - | 1 The Vice-President’s Pension Act, 1997 ( ACT NO. 30 OF 199 |
| the-victoria-memorial-act-1903.en. | pass | 4 | 1553 | 1553 | 1 (1553) | 1.0 | - | THE VICTORIA MEMORIAL ACT, 1903 |
| the-vidisha-bhilsa-ramlila-fair-ac | pass | 3 | 953 | 953 | 1 (953) | 1.0 | - | Bhilsa Ramlila Fair Act, 1956 |
| the-viksit-bharat-guarantee-for-ro | pass | 37 | 15166 | 14610 | 13 (1185/1196/1150/1113/1144/1261/928/1214…) | 1.0 | - | t—Guarantee for Rozgar And Ajeevika Mission (Gramin): Vb—G R |
| the-visva-bharati-act-1951.en.pdf | pass | 21 | 9911 | 9911 | 8 (1349/1252/1499/1098/1110/1109/1044/1450) | 0.93 | chunk0_ends_mid_sentence | THE VISVA-BHARATI ACT, 1951 |
| the-voluntary-surrender-of-salarie | pass | 2 | 589 | 589 | 1 (589) | 1.0 | - | r to make rule. 5. Repeal. 2 THE VOLUNTARY SURRENDER OF SALA |
| the-waqf-act-1995.en.pdf | pass | 57 | 33376 | 33287 | 27 (1154/1057/1160/1138/1303/1341/1178/1286…) | 1.0 | chunk0_ends_mid_sentence, chunk2_ends_mid_sentence, chunk5_ends_mid_sentence, chunk8_ends_mid_sentence, chunk11_ends_mid_sentence, chunk12_ends_mid_sentence | 1 The Unified Waqf Management, Empowerment, Efficiency and D |
| the-war-jagir-act-1948.en.pdf | reject | 15 | 4208 | 262 | 0 () | - | - | Awards Act, 1948. |
| the-warehousing-corporations-act-1 | pass | 18 | 8868 | 8868 | 8 (1170/1158/1109/1323/1192/1136/1217/560) | 1.0 | chunk7_ends_mid_sentence | THE WAREHOUSING CORPORATIONS ACT, 1962 |
| the-warehousing-corporations-suppl | pass | 3 | 587 | 587 | 1 (587) | 0.82 | missing_sections? | THE WAREHOUSING CORPORATIONS (SUPPLEMENTARY) ACT, 1965 |
| the-warehousing-development-and-re | pass | 19 | 9408 | 9227 | 8 (1159/1258/1105/1141/1146/1125/1135/1156) | 0.98 | chunk4_ends_mid_sentence | THE WAREHOUSING (DEVELOPMENT AND REGULATION) ACT, 2007 |
| the-wealth-tax-act-1957.en.pdf | review | 113 | 65095 | 64836 | 53 (1101/1450/1105/1101/1233/1291/1280/1208…) | 1.0 | review, chunk5_ends_mid_sentence, chunk13_ends_mid_sentence, chunk19_ends_mid_sentence, chunk23_ends_mid_sentence, chunk38_ends_mid_sentence, chunk40_ends_mid_sentence, chunk46_ends_mid_sentence, chunk48_ends_mid_sentence, chunk51_ends_mid_sentence, chunk52_ends_mid_sentence | THE WEALTH-TAX ACT, 1957 |
| the-weapons-of-mass-destruction-an | pass | 9 | 4412 | 4412 | 4 (863/1100/1182/1264) | 1.0 | chunk3_ends_mid_sentence | EAPONS OF MASS DESTRUCTION AND THEIR DELIVERY SYSTEMS (PROHI |
| the-west-godavari-district-assimil | pass | 3 | 633 | 520 | 1 (520) | - | - | THE WEST GODAVARI DISTRICT (ASSIMILATION OF LAWS ON FEDERAL  |
| the-west-khandesh-mehwassi-estates | pass | 6 | 1698 | 1636 | 1 (1636) | 1.0 | - | the territory of the Mehwassi Estates under the provisions o |
| the-white-phosphorus-matches-prohi | pass | 2 | 520 | 520 | 1 (520) | 1.0 | - | THE WHITE PHOSPHORUS MATCHES PROHIBITION ACT, 1913 |
| the-wild-life-protection-act-1972. | pass | 222 | 59798 | 40345 | 34 (1135/1327/1346/1110/1128/1122/1417/1315…) | 0.23 | missing_sections?, chunk0_ends_mid_sentence, chunk1_ends_mid_sentence, chunk8_ends_mid_sentence, chunk9_ends_mid_sentence, chunk21_ends_mid_sentence, chunk31_mid_section_start, chunk32_mid_section_start, chunk33_mid_section_start | The Wild Life (Protection) Act, 1972 |
| the-wild-life-protection-amendment | pass | 9 | 3293 | 2766 | 2 (1029/1734) | - | - | AnAct furtherto amendthe Wild Life (Protection)Act, 1912. |
| the-women-s-and-children-s-institu | pass | 4 | 1369 | 1369 | 1 (1369) | 1.0 | - | Institutions (Licensing) Act, 1956. |
| the-working-journalists-and-other- | pass | 16 | 7359 | 7359 | 6 (976/1216/1269/1438/1432/1026) | 0.86 | missing_sections? | the 2[Working Journalists and Other Newspaper Employees] (Co |
| the-working-journalists-fixation-o | pass | 9 | 2869 | 2869 | 2 (1269/1600) | 1.0 | - | THE WORKING JOURNALISTS (FIXATION OF RATES OF WAGES) ACT, 19 |
| the-works-of-defence-act-1903.en.p | pass | 18 | 8902 | 8902 | 8 (1058/1377/1161/1191/1326/1107/1105/575) | 1.0 | chunk7_ends_mid_sentence | The Works of Defence Act, 1903 |
| welfare-cess-act-1996.en.pdf | pass | 4 | 2102 | 2102 | 2 (1174/911) | 0.8 | missing_sections?, chunk1_ends_mid_sentence | WELFARE CESS ACT, 1996 |

## How to read this

- **gate reject** = would be dropped (scan, garbled, administrative notice). Open a few and confirm they really should be dropped.
- **sections found** = share of section numbers 1..max actually present in the text. Below 0.9 suggests lost or merged sections.
- **chunkN_mid_section_start / ends_mid_sentence** = a chunk boundary that is not clean. These are the cases the chunker still needs work on.
- Open `samples/` and read a few units start to finish.