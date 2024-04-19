INSERT INTO inventory_type (inventory_type_id, inventory_type_tableName, inventory_type_displayName) VALUES (1, "device", "Device");
INSERT INTO inventory (inventory_id, inventory_serial, inventory_displayName, inventory_isBroken, inventory_type_id) VALUES (1, "icf1000", "YI Home Camera", 0, 1);
INSERT INTO device_type (device_type_id, device_type_name) VALUES (1, "Camera");
INSERT INTO device (device_id, device_manufacturer, device_model, device_modelYear, device_version, device_serialNumber, device_notes, device_type_id, inventory_id) VALUES (1, "YI", "1080p Home Camera", 2016, "1.0", "555-5555", "YI camera NOTES!", 1, 1);
INSERT INTO inventory_attribute (inventory_attribute_id, inventory_attribute_name, inventory_attribute_displayName, inventory_attribute_dataType, inventory_attribute_status, inventory_attribute_secondaryTable, inventory_type_id) VALUES (1, "");
SELECT * FROM inventory_attribute;