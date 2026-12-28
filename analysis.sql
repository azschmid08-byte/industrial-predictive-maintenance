--Calculates the overall equipment failure rate
SELECT
    COUNT(*) AS total_observations,
    SUM(machine_failure) AS total_failures,
    ROUND(AVG(machine_failure) * 100, 2) AS failure_rate
FROM equipment;
--Caclulates failure rate across product types 
SELECT
    type,
    COUNT(*) AS observations,
    SUM(machine_failure) AS failures,
    ROUND(AVG(machine_failure) * 100, 2) AS failure_rate
FROM equipment
GROUP BY type
ORDER BY failure_rate DESC;
--Calculates failure rate across wear bands
SELECT
    wear_band,
    COUNT(*) AS observations,
    SUM(machine_failure) AS failures,
    ROUND(AVG(machine_failure) * 100, 2) AS failure_rate
FROM equipment
GROUP BY wear_band
ORDER BY wear_band;
--Validates the data by checking for duplicate IDs, missing torque values, and invalid failure values
SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT udi) AS unique_ids,
    SUM(CASE WHEN torque_nm IS NULL THEN 1 ELSE 0 END)
        AS missing_torque,
    SUM(CASE WHEN machine_failure IS NULL
        OR machine_failure NOT IN (0, 1)
        THEN 1 ELSE 0 END) AS invalid_failure_values
FROM equipment;
--Compares average operating conditions between the failed and non-failed machines
SELECT
    machine_failure,
    COUNT(*) AS observations,
    ROUND(AVG(torque_nm), 2) AS average_torque,
    ROUND(AVG(rotational_speed_rpm), 2) AS average_rpm,
    ROUND(AVG(tool_wear_min), 2) AS average_tool_wear,
    ROUND(AVG(temperature_difference), 2) AS average_temp_difference
FROM equipment
GROUP BY machine_failure;
--Compares the product failure rates when tool wear reaches atleast 200 minutes
SELECT
    type,
    COUNT(*) AS observations,
    SUM(machine_failure) AS failures,
    ROUND(AVG(machine_failure) * 100, 2) AS failure_rate
FROM equipment
WHERE tool_wear_min >= 200
GROUP BY type
ORDER BY failure_rate DESC;