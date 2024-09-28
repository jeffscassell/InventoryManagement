import React from "react";
import { Form } from "react-bootstrap/Form";

interface InventoryTypeAttribute  {
    displayName: string;
    isRequired: boolean;
    formType: string;
    formTypeSubData?: string[];
}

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
// select a type of inventory to be added
// retrieve that inventory's type attributes

export default function AddInventoryForm() {

    const handleTypeSelection = (event: React.ChangeEvent<HTMLSelectElement>) => {
        setTypeSelection(event.currentTarget.value);

        // fetch selected inventory type attributes
        const bookAttributes: InventoryTypeAttribute[] = [
            {displayName: "Title", isRequired: true, formType: "inputField"},
            {displayName: "Author", isRequired: true, formType: "dropdown", formTypeSubData: ["Dan Abnett", "OccupyTheWeb", "Glen Cook", "Brandon Sanderson"]},
            {displayName: "Book Edition", isRequired: false, formType: "inputField"},
            {displayName: "ISBN (10 or 13)", isRequired: true, formType: "inputField"},
            {displayName: "Publishing Year", isRequired: false, formType: "inputField"},
            {displayName: "Page Count", isRequired: false, formType: "inputField"}
        ]
        if (event.currentTarget.value === "BOOK") {
            setAttributeFormElements(bookAttributes);
        } else {
            setAttributeFormElements([]);
        }
    };

    const fetchInventoryTypeAttributes = async (selectedType: string) => {
        const response = await fetch("/api/get/inventoryTypeAttributes", {
            method: "POST",
            body: JSON.stringify({ inventoryType: selectedType }),
            headers: { "Content-Type": "application/json" }
        });
        const data = await response.json();
        return data;
    }

    const [typeSelection, setTypeSelection] = React.useState<string>("");
    const [attributeFormElements, setAttributeFormElements] = React.useState<InventoryTypeAttribute[]>([]);

    const handleSubmit = (event: React.FormEvent<HTMLFormElement>) => {
        //
    }

    // React.useEffect(() => {
    //     const fetchInventoryTypes = async () => {
    //         const response = await fetch("/api/get/inventoryTypes");
    //         const data = await response.json();
    //         setInventoryTypes(data);
    //     }

    //     fetchInventoryTypes();
    // }, [])


    return (
        <>
            <form id="selectionForm">
                <label className="label">Choose an inventory type:</label>
                <select value={typeSelection} onChange={handleTypeSelection}>
                    <option value="default">Select an inventory type</option>
                    {inventoryTypes.map((inventoryType, index) => <option value={inventoryType.key} key={index + 1}>{inventoryType.displayName}</option>)};
                </select>
            </form>
            
            <br />

            <form id="elementsForm" onSubmit={handleSubmit}>
                {attributeFormElements.map(( attribute, index ) => {

                    const [input, setInput] = React.useState<string>("");

                    switch (attribute.formType) {
                    case 'inputField':
                        return <><InputField displayName={attribute.displayName} key={index} /><br /></>
                        break;
                    case 'dropdown':
                        return <><Dropdown options={attribute.formTypeSubData ? attribute.formTypeSubData : []} displayName={attribute.displayName} /><br /></>
                        break;
                    case 'checklist':
                        return <><Checklist /><br /></>
                        break;
                    case 'textArea':
                        return <><TextArea /><br /></>
                        break;
                    default:
                        return <label>Hello</label>
                    }
                })
                }
                <button type="submit">Submit</button>
            </form>
        </>
    )
}