import Checklist from "./Checklist";
import Dropdown from "./Dropdown";
import InputField from "./InputField";
import TextArea from "./TextArea";
import { useState, useEffect, ReactNode } from "react";

interface InventoryTypeAttribute  {
    displayName: string;
    isRequired: boolean;
    formType: string;
    formTypeSubData?: null;
}


const bookAttributes: InventoryTypeAttribute[] = [
    {displayName: "title", isRequired: true, formType: "inputField"},
    {displayName: "Author", isRequired: true, formType: "dropdown"},
    {displayName: "Book Edition", isRequired: false, formType: "inputField"},
    {displayName: "ISBN (10 or 13)", isRequired: true, formType: "inputField"},
    {displayName: "Publishing Year", isRequired: false, formType: "inputField"},
    {displayName: "Page Count", isRequired: false, formType: "inputField"}
]

interface InventoryType {
    key: string,
    displayName: string
}

const inventoryTypes: InventoryType[] = [
    {key: "BOOK", displayName: "Book"},
    {key: "DEVICE", displayName: "Device"},
    {key: "IO_CABLE", displayName: "IO Cable"},
    {key: "EQUIPMENT", displayName: "Equipment"}
]

const AddInventoryForm = () => {

    const handleTypeSelection = (event: React.ChangeEvent<HTMLSelectElement>) => {
        setTypeSelection(event.currentTarget.value);

        
        setAttributeFormElements(bookAttributes);
    }

    const fetchInventoryAttributes = async (selectedType: string) => {
        const response = await fetch("/api/get/inventoryTypeAttributes", {
            method: "POST",
            body: JSON.stringify({ inventoryType: selectedType }),
            headers: { "Content-Type": "application/json" }
        });
        const data = await response.json();
        return data;
    }
        
    // const selection: string = event.currentTarget.value;

    // const fieldsArray = inventoryTypeAttributes.map( attribute => {
    //     switch (attribute.formType) {
    //         case 'inputField':
    //             return <InputField></InputField>
    //             break;
    //         case 'dropdown':
    //             return <Dropdown></Dropdown>
    //             break;
    //         case 'checklist':
    //             return <Checklist></Checklist>
    //             break;
    //         case 'textArea':
    //             return <TextArea></TextArea>
    //             break;
    //         default:
    //             return <label>Hello</label>
    //     }
    // })
    // setAttributeFormElements(fieldsArray);

    const [typeSelection, setTypeSelection] = useState<string>("");
    const [attributeFormElements, setAttributeFormElements] = useState<InventoryTypeAttribute[]>([]);

    // useEffect(() => {
    //     const fetchInventoryTypes = async () => {
    //         const response = await fetch("/api/get/inventoryTypes");
    //         const data = await response.json();
    //         setInventoryTypes(data);
    //     }

    //     fetchInventoryTypes();
    // }, [])

    // const [inventoryTypes, setInventoryTypes] = useState(inventoryTypes);

    // const [attributesForm, setAttributesForm] = useState([]);

    // const setAttributesForm = () => {
        
    // }


    return (
        <>
            <form>
                <label className="label">Choose an inventory type:</label>
                <select value={typeSelection} onChange={handleTypeSelection}>
                    <option value="default" key="0">Select an inventory type</option>
                    {inventoryTypes.map((inventoryType, index) => <option value={inventoryType.key} key={index + 1}>{inventoryType.displayName}</option>)};
                </select>
            </form>
            
            <form id="attributesForm">
                {attributeFormElements.map( attribute => {
                    switch (attribute.formType) {
                    case 'inputField':
                        return <><InputField></InputField><br></br></>
                        break;
                    case 'dropdown':
                        return <><Dropdown></Dropdown><br></br></>
                        break;
                    case 'checklist':
                        return <><Checklist></Checklist><br></br></>
                        break;
                    case 'textArea':
                        return <><TextArea></TextArea><br></br></>
                        break;
                    default:
                        return <label>Hello</label>
                    }
                })
                }
            </form>
        </>
    )
}

export default AddInventoryForm;