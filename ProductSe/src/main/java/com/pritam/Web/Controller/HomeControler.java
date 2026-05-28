package com.pritam.Web.Controller;

import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class HomeControler {
    @RequestMapping("/")
    public String greet(){
        return "Hello Pritam!" ;
    }

    @RequestMapping("/login")
    public String login(){
        return "Please Login first!" ;
    }
}
