CREATE OR REPLACE PROCEDURE etl.create_tables_from_temp()
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO voivodeship (voivodeship)
    SELECT ap.voivodeship
    FROM address_points_nearest ap
    ON CONFLICT (voivodeship) DO NOTHING;

    INSERT INTO city (voivodeship_id, city)
    SELECT v.id, ap.miejscowosc
    FROM address_points_nearest ap
    JOIN voivodeship v ON v.voivodeship = ap.voivodeship
    ON CONFLICT (voivodeship_id, city) DO NOTHING;

    INSERT INTO street (street)
    SELECT DISTINCT ulica
    FROM address_points_nearest
    ON CONFLICT (street) DO NOTHING;

    INSERT INTO address_point (city_id, street_id, house_number, geometry, postal_code)
    SELECT c.id, s.id, ap.numerporzadkowy, ap.addr_geom, ap.kodpocztowy
    FROM address_points_nearest ap
    JOIN voivodeship v ON v.voivodeship = ap.voivodeship
    JOIN city c ON c.voivodeship_id = v.id AND c.city = ap.miejscowosc
    JOIN street s ON s.street = ap.ulica
    ON CONFLICT (city_id, street_id, house_number, postal_code) DO NOTHING;

    INSERT INTO building_data (address_point_id, build_date, area, floors_num, geometry, addr_distance)
    SELECT apoint.id, ap.x_dataUtworzenia, ap.powierzchnia, ap.liczbakondygnacji, ap.bdot_geom, ap.addr_distance
    FROM address_points_nearest ap
    JOIN voivodeship v ON v.voivodeship = ap.voivodeship
    JOIN city c ON c.voivodeship_id = v.id AND c.city = ap.miejscowosc
    JOIN street s ON s.street = ap.ulica
    JOIN address_point apoint ON apoint.city_id = c.id AND apoint.street_id = s.id
        AND apoint.house_number = ap.numerporzadkowy AND ST_Equals(apoint.geometry, ap.addr_geom)
    ON CONFLICT DO NOTHING;
END;
$$;