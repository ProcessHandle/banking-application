-- MySQL dump 10.13  Distrib 8.0.44, for Win64 (x86_64)
--
-- Host: localhost    Database: bankdb
-- ------------------------------------------------------
-- Server version	8.0.44

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` int NOT NULL AUTO_INCREMENT,
  `username` varchar(50) DEFAULT NULL,
  `password` varchar(255) DEFAULT NULL,
  `first_name` varchar(50) DEFAULT NULL,
  `last_name` varchar(50) DEFAULT NULL,
  `ssn` varchar(20) DEFAULT NULL,
  `address` varchar(255) DEFAULT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `approved` tinyint(1) DEFAULT '0',
  `is_admin` tinyint(1) DEFAULT '0',
  `balance` float DEFAULT '0',
  `account_number` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'admin','$2b$12$KIXQZQ8Q1Q1Q1Q1Q1Q1Q1uOq5nEXAMPLEHASHEDPASSWORD1234567890',NULL,NULL,NULL,NULL,NULL,1,1,0,NULL),(2,'john_doe','$2b$12$examplehash1','John','Doe','123-45-6789','123 Main St','555-1111',1,0,500,'1000000001'),(3,'jane_smith','$2b$12$examplehash2','Jane','Smith','987-65-4321','456 Oak Ave','555-2222',1,0,1200,'1000000002'),(4,'pending_user1','$2b$12$examplehash3','Mike','Brown','111-22-3333','789 Pine Rd','555-3333',1,0,0,'6545307600'),(5,'pending_user2','$2b$12$examplehash4','Sara','Wilson','444-55-6666','321 Elm St','555-4444',1,0,0,'2072054378'),(6,'SteveI','scrypt:32768:8:1$SEPzoMax2xMoYBe3$10890717807b56345bffd8d924add2f28faac5a0d4a45ef23c3603c72032de9d5f43220f953d1826312d66ee60d6ffb136ded8d35acc8497c02b0ce74a09e1cc','Steve','Ingraham','129129412941','101 Apple Street','123 456 7891',1,1,214.22,'1000000003'),(8,'SteveI2','scrypt:32768:8:1$WalW7NoO1L2S7pHj$82395f951afe61a79a527e71107e73939f06781f99df3f6c32113e442afcf62152736f9053498366dcc16f5ca9b5f7a46187cf6e740b3e00465283996449b1f1','Steve','I2','129129412941','41 Walnut Ln','5705273400',1,0,29.78,'1382496528');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-04-06 17:50:03
