<?php
      // Using DESCRIBE
      $result = mysqli_query($conn, "DESCRIBE my_table");
      while ($row = mysqli_fetch_assoc($result)) {
          echo $row['Field']."-".$row['Type']."\n";
      }
   
      // Using SHOW COLUMNS
      $result = mysqli_query($conn, "SHOW COLUMNS FROM my_table");
      while ($row = mysqli_fetch_assoc($result)) {
          echo $row['Field']."-".$row['Type']."\n";
      }
?>