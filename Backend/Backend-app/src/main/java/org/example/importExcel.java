package org.example;

import org.apache.poi.ss.usermodel.*;
import org.apache.poi.xssf.usermodel.XSSFWorkbook;

import java.io.File;
import java.io.FileInputStream;
import java.sql.Connection;
import java.sql.DriverManager;

public class importExcel {

    String fileLocation = "C:\\users\\hp\\desktop\\paint_info.xlsx";

            public void sendFile(){

                try{
                    FileInputStream is = new FileInputStream(new File(fileLocation));

                    XSSFWorkbook workBook = new XSSFWorkbook(is) ;
                    String shitName = workBook.getSheetName(0);
                    Sheet sheet = workBook.getSheetAt(0);
                    System.out.print(shitName);
                    System.out.println(sheet.getLastRowNum());
                    int sheetNumber = sheet.getLastRowNum()-2;

                    FormulaEvaluator evaluator = workBook.getCreationHelper().createFormulaEvaluator();


                    for(int i = 1; i<sheetNumber; i++){
                        Row row = sheet.getRow(i);



                        for(int j=0; j<row.getLastCellNum();j++){
                            Cell cell = row.getCell(j);

                            CellValue cellValue = evaluator.evaluate(cell);

                            switch(cellValue.getCellType()){
                                case STRING:
//                                    System.out.println(cellValue.getStringValue());
                                    break;

                                case NUMERIC:
//                                    System.out.println(cellValue.getNumberValue());
                                    break;
                            }
                        }
                    }
                }
                catch(Exception e){
                    e.printStackTrace();
                }






            }



}
