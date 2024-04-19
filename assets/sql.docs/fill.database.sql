# seeds for inventory_type
INSERT INTO inventory_type (inventory_type_id, inventory_type_tableName, inventory_type_displayName) VALUES (1, "device", "Device");

# seeds for inventory_attributes
	# device
INSERT INTO inventory_attribute (inventory_attribute_id, inventory_attribute_name, inventory_attribute_displayName, inventory_attribute_dataType, inventory_attribute_status, inventory_attribute_secondaryTable, inventory_type_id) VALUES (1, "device_manufacturer", "Manufacturer", 'str', 'active', "SELECT manufacturer_name FROM device NATURAL JOIN manufacturer" , 1);
INSERT INTO inventory_attribute (inventory_attribute_id, inventory_attribute_name, inventory_attribute_displayName, inventory_attribute_dataType, inventory_attribute_status, inventory_attribute_secondaryTable, inventory_type_id) VALUES (2, "device_model", "Model", 'str', 'active', NULL , 1);
INSERT INTO inventory_attribute (inventory_attribute_id, inventory_attribute_name, inventory_attribute_displayName, inventory_attribute_dataType, inventory_attribute_status, inventory_attribute_secondaryTable, inventory_type_id) VALUES (3, "device_modelYear", "Model Year", 'int', 'active', NULL , 1);
INSERT INTO inventory_attribute (inventory_attribute_id, inventory_attribute_name, inventory_attribute_displayName, inventory_attribute_dataType, inventory_attribute_status, inventory_attribute_secondaryTable, inventory_type_id) VALUES (4, "device_version", "Version", 'str', 'active', NULL , 1);
INSERT INTO inventory_attribute (inventory_attribute_id, inventory_attribute_name, inventory_attribute_displayName, inventory_attribute_dataType, inventory_attribute_status, inventory_attribute_secondaryTable, inventory_type_id) VALUES (5, "device_serialNumber", "Serial Number", 'str', 'active', NULL , 1);
INSERT INTO inventory_attribute (inventory_attribute_id, inventory_attribute_name, inventory_attribute_displayName, inventory_attribute_dataType, inventory_attribute_status, inventory_attribute_secondaryTable, inventory_type_id) VALUES (6, "device_notes", "Notes", 'str', 'active', NULL , 1);
INSERT INTO inventory_attribute (inventory_attribute_id, inventory_attribute_name, inventory_attribute_displayName, inventory_attribute_dataType, inventory_attribute_status, inventory_attribute_secondaryTable, inventory_type_id) VALUES (7, "device_type", "Device Type", 'str', 'active', 'SELECT device_type_name FROM device NATURAL JOIN device_type' , 1);

# seeds for device_type
INSERT INTO device_type (device_type_id, device_type_name) VALUES (1, "Camera");

# seeds for manufacturer
INSERT INTO manufacturer (manufacturer_id, manufacturer_name) VALUES (1, "YI");

# seeds for device_address_type

# seeds for network_protocol

# seeds for feature

# add device
INSERT INTO inventory (inventory_id, inventory_serial, inventory_displayName, inventory_isBroken, inventory_type_id) VALUES (1, "icf1000", "YI Home Camera", 0, 1);
INSERT INTO device (device_id, device_model, device_modelYear, device_version, device_serialNumber, device_notes, device_type_id, inventory_id, manufacturer_id) VALUES (1, "1080p Home Camera", 2016, "1.0", "555-5555", "YI camera NOTES!", 1, 1, 1);

# add book

SELECT * FROM inventory_attribute;
INSERT INTO inventory NATURAL JOIN inventory_type (inventory_id, inventory_serial, inventory_displayName, inventory_isBroken, inventory_type_tableName, inventory_type_displayName) VALUES ();