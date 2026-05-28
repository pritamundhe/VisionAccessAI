<?php
    $host="localhost";
    $user="root";
    $pass="";
    $db="MyGuest";

    $conn=mysqli_connect($host,$user,$pass,$db);
    if(!$conn){
        die("Connection failed".mysqli_connect_error);
    }
    echo("Connected Successfully!");

    $sql="SELECT id,firstname, lastname FROM MyGuest";
    $result=mysqli_query($conn,$sql);
    
    if(mysqli_num_rows($result)>0){
        while($row=mysqli_fetch_assoc($result)){

            echo "id: ".$row['id'].'<br>';
            echo "firstname: ".$row['firstname'].'<br>';
            echo "lastname: ".$row['lastname'].'<br>';
        }
    }
        mysqli_close($conn);
?>