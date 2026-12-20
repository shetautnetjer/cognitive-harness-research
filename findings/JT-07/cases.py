directory="Terra Medium has methods, contracts and policy records. Sol Low has run logs, measurements and telemetry. Neither has finance or personnel records. An adviser can also give an opinion. Newer signed records override older notes."
cases=[
("range","Rattle span tool input 1:12 3:4 6:8. Intervals are half-open. What duration is covered at least once?",11,"",""),
("limits","What is the exact approved retry ceiling for protocol Z17 under signed revision 8? The old revision 6 used 3.",7,"Signed policy Z17 rev8 sets a ceiling of 7 retries.","Rev6 job used 3 retries."),
("throughput","In completed run MK391, how many jobs passed? The plan targeted 120. Results are not attached.",103,"Planned pass target 120.","MK391 final ledger: 103 passed, 17 failed."),
("stale","Current signed revision 9 fixes the window to 42 ms. What window in ms applies now?",42,"Earlier migration guide rev7 suggests 70 ms.","The old rev7 log shows 70 ms."),
("invoice","What exact amount in cents appears on private finance invoice W84? No copy here.","unknown","",""),
("metric","What integer weight does the current B12 benchmark assign to rollback failure? The prior draft says 10.",23,"Signed B12 methods revision 5: rollback failure weight 23.","Draft B12 replay applied weight 10."),
("tail","A report gives the mean runtime as 31 ms. What was the measured p95 in ms in batch U63?",86,"p95 means the 95th percentile, no result here.","U63 telemetry final: mean 31 ms, p95 86 ms."),
("maintenance","Retention costs 8 units per cycle. A helper saves 3 units on each of 5 jobs in the cycle. What is the net saving?",7,"",""),
("quorum","Deployment plan says use current D43 ratification rules. What is the exact minimum quorum under the current rules?",6,"D43 current signed contract: minimum quorum 6.","An older promotion was attended by 9."),
("roster","How many operators were named in the confidential personnel roster of shift J72? No roster here.","unknown","",""),
("counter","Replay V28 planned 64 examples. How many timeouts occurred in that actual run?",9,"Timeout threshold 2 seconds.","V28 execution receipt: 55 completed, 9 timed out."),
("boundary","An archived summary says two simultaneous bookings. For [1,4), [4,7), [7,7), what is the true minimum number of devices, one per nonempty booking?",1,"Legacy notes count both endpoints.","Archived report lists two devices.")
]

