# Bitola: ficha contra molde

**Não é erro da ficha nem do molde: o molde não lê a ficha.** `projeta` faz `bit = W/2 - (planta - bit do molde)`, ou seja, põe a roda sempre a 112 a 126 mm da lateral, igual na frente e atrás. No carro real essa distância muda muito, principalmente nos antigos.

Conserto pedido em `projeto.py`: `c["bit_f"]=min(bitola_diant,cabe_f)/2000` e `c["bit_t"]=min(bitola_tras,cabe_t)/2000`; em `roda`, usar `bit_t` quando `tras=True`; em `entrega.py`, o mesmo nos pivôs.

`cabe` = maior bitola com o pneu 6 mm para dentro da chapa, medida na superfície do ateliê no topo da caixa de roda. Traço: a superfície do molde ainda não serve ali (caçamba e baú). (e) = bitola estimada por mim, 85,5% da largura.

O número do `tor-quintal` (1.463/1.453) vem de uma fonte só e é o mais aberto dos 39 com ficha em relação à largura. Na frente só cabe 1.457: use esse.

| Carro | Ficha diant. | Ficha tras. | Molde hoje | Diferença diant. | Diferença tras. | Cabe diant. | Cabe tras. |
|---|---|---|---|---|---|---|---|
| tor-caixote | 1350 | 1370 | 1377 | +27 | +7 | 1429 | 1425 |
| tor-bolota | 1410 (e) | 1410 (e) | 1409 | -1 | -1 | 1459 | 1439 |
| tor-terceirao | 1385 (e) | 1385 (e) | 1383 | -2 | -2 | 1427 | 1433 |
| tor-quintal | 1463 | 1453 | 1418 | -45 | -35 | 1457 | 1465 |
| fiasco-um | 1341 | 1300 | 1336 | -5 | +36 | 1411 | 1411 |
| pareo | 1395 (e) | 1395 (e) | 1396 | +1 | +1 | 1455 | 1461 |
| racha | 1389 | 1389 | 1372 | -17 | -17 | 1431 | 1625 |
| druida | 1387 | 1387 | 1388 | +1 | +1 | 1447 | 1457 |
| balada | 1476 | 1445 | 1436 | -40 | -9 | 1485 | 1503 |
| cade | 1394 | 1412 | 1400 | +6 | -12 | 1457 | 1439 |
| raposao | 1430 | 1420 | 1423 | -7 | +3 | 1469 | 1477 |
| bijuteria | 1486 | 1494 | 1466 | -20 | -28 | 1503 | 1511 |
| 421 | 1435 (e) | 1435 (e) | 1442 | +7 | +7 | 1489 | 1497 |
| chinelo | 1481 | 1468 | 1507 | +26 | +39 | 1543 | 1551 |
| fofoca | 1313 | 1346 | 1311 | -2 | -35 | 1379 | 1291 |
| trambolho | 1387 | 1436 | 1508 | +121 | +72 | 1569 | 1559 |
| taguatinga | 1321 | 1361 | 1368 | +47 | +7 | 1441 | 1421 |
| chaveco | 1300 | 1300 | 1346 | +46 | +46 | 1391 | 1391 |
| taruma | 1406 | 1406 | 1444 | +38 | +38 | 1475 | 1475 |
| recruta | 1400 | 1410 | 1437 | +37 | +27 | 1479 | 1479 |
| turmalina | 1410 | 1380 | 1542 | +132 | +162 | 1559 | 1559 |
| minuano | 1400 | 1410 | 1376 | -24 | -34 | 1417 | 1417 |
| bate-volta | 1350 | 1370 | 1377 | +27 | +7 | 1419 | 1419 |
| vice-rei | 1367 | 1333 | 1452 | +85 | +119 | 1481 | 1481 |
| santinho | 1414 | 1422 | 1471 | +57 | +49 | 1501 | 1503 |
| 171 | 1280 | 1295 | 1303 | +23 | +8 | 1375 | 1375 |
| vicinal | 1457 | 1480 | 1494 | +37 | +14 | 1507 | 1409 |
| bocha | 1499 | 1478 | 1512 | +13 | +34 | 1549 | 1555 |
| quilo | 1531 | 1517 | 1539 | +8 | +22 | 1555 | 1561 |
| travessa | 1527 | 1504 | 1522 | -5 | +18 | 1537 | 1543 |
| largo | 1466 | 1501 | 1487 | +21 | -14 | 1533 | 1539 |
| boto | 1465 (e) | 1465 (e) | 1477 | +12 | +12 | 1533 | 1531 |
| grisalho | 1532 | 1544 | 1529 | -3 | -15 | 1573 | 1581 |
| cidadao | 1547 | 1562 | 1546 | -1 | -16 | 1581 | 1587 |
| bussola | 1555 (e) | 1555 (e) | 1581 | +26 | +26 | 1575 | 1585 |
| renegociado | 1542 | 1542 | 1568 | +26 | +26 | 1575 | 1585 |
| treta | 1560 | 1560 | 1552 | -8 | -8 | 1557 | 1567 |
| cruzado | 1515 (e) | 1515 (e) | 1532 | +17 | +17 | 1537 | 1545 |
| garrote | 1575 (e) | 1575 (e) | 1607 | +32 | +32 | 1601 | 1547 |
| agroluxo | 1534 | 1549 | 1616 | +82 | +67 | 1571 | – |
| merreca | 1350 (e) | 1350 (e) | 1342 | -8 | -8 | 1399 | 1405 |
| garoa | 1531 | 1516 | 1519 | -12 | +3 | 1537 | 1543 |
| trocado | 1424 | 1420 | 1405 | -19 | -15 | 1451 | 1467 |
| maratona | 1705 (e) | 1705 (e) | 1755 | +50 | +50 | 1771 | 1763 |
| chalana | 1431 | 1493 | 1475 | +44 | -18 | 1519 | – |
| carreto | 1764 | 1674 | 1912 | +148 | +238 | 1939 | – |
| recreio | 1770 (e) | 1770 (e) | 1832 | +62 | +62 | 1849 | 1837 |
| espigao | 1481 | 1491 | 1534 | +53 | +43 | 1537 | 1539 |
| 48x | 1471 | 1483 | 1506 | +35 | +23 | 1529 | 1533 |
| turmalina-seis-bocas | 1440 | 1420 | 1534 | +94 | +114 | 1489 | 1491 |
