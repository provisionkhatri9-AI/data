package org.example;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;

public class DOA {

    Connection con = new DBconnection().getConnection();

    String sql = "SELECT * FROM color ORDER BY id";


    public void getData(){
        try
        {
            PreparedStatement ps = con.prepareStatement(sql);
            ResultSet rs = ps.executeQuery();


            while(rs.next()){
                try{

                    Paint paint = new Paint(
                            rs.getString("type"),
                            rs.getString("colorname"),
                            rs.getString("basename"),
                            rs.getInt("litreperitem"),
                            rs.getInt("stock"),
                            rs.getInt("price")

                    );

                }
                catch (Exception e){
                    System.out.print("invalid");
                }


            }
        }
        catch (Exception e){
            System.out.print("ok");
        }
    }
}
