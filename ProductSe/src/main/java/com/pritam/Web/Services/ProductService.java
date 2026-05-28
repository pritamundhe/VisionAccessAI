package com.pritam.Web.Services;

import com.pritam.Web.Model.Product;
import org.springframework.stereotype.Service;

import java.util.Arrays;
import java.util.List;

@Service
public class ProductService {

    List<Product> products= Arrays.asList(
            new Product(101,"Fan",200),
            new Product(102,"Iphone",50000));

    public List<Product> getProducts() {
        return products;
    }
}
