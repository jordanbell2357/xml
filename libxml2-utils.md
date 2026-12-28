# libxml2-utils: xmllint

<https://www.baeldung.com/linux/xmllint>

```console
xmllint --noout --schema usage.xsd TestGBDataHourlyNineDaysBinnedDaily.xml

TestGBDataHourlyNineDaysBinnedDaily.xml:72: element ServiceDeliveryPoint: Schemas validity error : Element '{http://naesb.org/espi}ServiceDeliveryPoint': This element is not expected. Expected is one of ( {http://naesb.org/espi}status, {http://naesb.org/espi}serviceDeliveryPoint, {http://naesb.org/espi}amiBillingReady, {http://naesb.org/espi}checkBilling, {http://naesb.org/espi}connectionState, {http://naesb.org/espi}estimatedLoad, {http://naesb.org/espi}grounded, {http://naesb.org/espi}isSdp, {http://naesb.org/espi}isVirtual, {http://naesb.org/espi}minimalUsageExpected ).
TestGBDataHourlyNineDaysBinnedDaily.xml fails to validate
```
