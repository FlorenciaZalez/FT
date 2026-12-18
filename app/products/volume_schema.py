"""PostgreSQL upgrade shared by Alembic and runtime schema initialization."""

UPGRADE_VOLUME_SQL = """
DO $$
BEGIN
    IF EXISTS (
        SELECT 1 FROM information_schema.columns
        WHERE table_schema = current_schema() AND table_name = 'products'
          AND column_name = 'volume_m3' AND numeric_scale < 12
    ) THEN
        ALTER TABLE products ALTER COLUMN volume_m3 TYPE NUMERIC(20, 12);
        UPDATE products
        SET volume_m3 = width_cm * height_cm * depth_cm * 0.000001
        WHERE width_cm > 0 AND height_cm > 0 AND depth_cm > 0
          AND (volume_m3 IS NULL OR volume_m3 = 0 OR
               volume_m3 = round(width_cm * height_cm * depth_cm * 0.000001, 4));
        ALTER TABLE charges
            ALTER COLUMN total_m3 TYPE NUMERIC(23, 12),
            ALTER COLUMN accumulated_m3 TYPE NUMERIC(23, 12);
        ALTER TABLE billing_documents ALTER COLUMN accumulated_m3 TYPE NUMERIC(23, 12);
    END IF;
END $$;
"""
