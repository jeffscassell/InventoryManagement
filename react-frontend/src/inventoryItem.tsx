import { ItemType } from "./types"



interface Properties {
    // an object that can be indexed with strings, to return a string or boolean value
    // e.g., properties["title"] -> "Fight Club"
    [key: string]: boolean | string
}

// abstract
class InventoryItem {
    #itemAttributes: ItemAttributes
    #itemType: ItemType
    
    constructor(itemAttributes: ItemAttributes, itemType: ItemType) {
        this.#itemAttributes = itemAttributes
        this.#itemType = itemType
    }
    
    getDisplayName(): string {
        throw new Error("method getDisplayName() must be implemented")
    }

    getItemType(): string {
        return this.#itemType
    }

    getProperty(property: string) {
        return this.#itemAttributes.get(property)
    }
}


class ItemAttributes {
    #properties

    constructor(properties: Properties) {
        this.#properties = properties
    }

    get(property: string) {
        return this.#properties[property] || ""
    }
}



class Book extends InventoryItem {
    constructor(itemAttributes: ItemAttributes) {
        super(itemAttributes, ItemType.BOOK)
    }

    getDisplayName(): string {
        const title = this.getProperty("title") as string
        
        if (!title)
            throw new Error("No title found on book")

        return title
    }
}