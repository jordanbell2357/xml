# Issues

"Result of dstEndRule must be greater than result of dstStartRule" is true for Northern Hemisphere schedules and should be reversed for Southern Hemisphere.

End of billingPeriod (2014-06-29T04:00:00Z): ElectricPowerUsageSummary is stamped at the end of the 28-day period (2014-06-01T04:00Z + 28d), even though its statusTimeStamp, currentBillingPeriodOverAllConsumption/timeStamp, and billToDate go two days ahead to 2014-07-01T04:00:00Z.

