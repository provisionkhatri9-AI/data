package org.example;


import java.sql.Connection;
import java.sql.DriverManager;

public class DBconnection {

    public Connection getConnection(){

        try{
            String URL = "jdbc:postgresql://localhost:5432/berger";
            String user = "postgres";
            String password = "provision12";

            Connection con = DriverManager.getConnection(URL,user,password);
            System.out.print("success");
            return con;
        }
        catch(Exception e){
            System.out.print("erro");
            throw new RuntimeException(e);

        }
    }


}
