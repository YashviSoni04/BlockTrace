// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract BlockTrace {

    struct Product {
        string productId;
        string name;
        string batchId;
        string manufacturer;
        string location;
        uint timestamp;
    }

    Product[] public products;

    function addProduct(
        string memory _productId,
        string memory _name,
        string memory _batchId,
        string memory _manufacturer,
        string memory _location
    ) public {
        products.push(Product(
            _productId,
            _name,
            _batchId,
            _manufacturer,
            _location,
            block.timestamp
        ));
    }

    function getProductsCount() public view returns (uint) {
        return products.length;
    }

    function getProduct(uint index) public view returns (
        string memory,
        string memory,
        string memory,
        string memory,
        string memory,
        uint
    ) {
        Product memory p = products[index];
        return (p.productId, p.name, p.batchId, p.manufacturer, p.location, p.timestamp);
    }

    function updateLocation(uint index, string memory newLocation) public {
        require(index < products.length, "Invalid index");
        products[index].location = newLocation;
    }
}
