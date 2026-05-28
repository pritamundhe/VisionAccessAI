package com.pritam.Web.Controller;

import com.pritam.Web.Model.Product;
import com.pritam.Web.Services.ProductService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.ResponseBody;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;

@RestController
public class ProductController {
    @Autowired
    ProductService service;

    @RequestMapping("/product")
    @ResponseBody
    public List<Product> products(){
        return service.getProducts();
    }
}
