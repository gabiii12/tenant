-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 12, 2025 at 05:10 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `tenant_management`
--

-- --------------------------------------------------------

--
-- Table structure for table `complaints`
--

CREATE TABLE `complaints` (
  `id` int(11) NOT NULL,
  `room_number` varchar(10) NOT NULL,
  `tenant_name` varchar(100) NOT NULL,
  `complaint` text NOT NULL,
  `status` enum('PENDING','RESOLVED') DEFAULT 'PENDING',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `complaints`
--

INSERT INTO `complaints` (`id`, `room_number`, `tenant_name`, `complaint`, `status`, `created_at`) VALUES
(1, '101A', 'TRINIDAD, ALFONZO GABRYL D', 'FIX BATHROOM\r\n', 'RESOLVED', '2025-12-12 15:56:36'),
(2, '101A', 'TRINIDAD, ALFONZO GABRYL D', 'NO WATER\r\n', 'RESOLVED', '2025-12-12 15:57:17'),
(3, '102', 'DOMING, MARY GRACE D.', 'WALA KURYENTE', 'PENDING', '2025-12-12 16:07:00');

-- --------------------------------------------------------

--
-- Table structure for table `tenants`
--

CREATE TABLE `tenants` (
  `room_number` varchar(10) DEFAULT NULL,
  `tenant_name` varchar(50) DEFAULT NULL,
  `password` varchar(10) NOT NULL,
  `balance` int(11) DEFAULT NULL,
  `status` enum('UNPAID','PAID','','') DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tenants`
--

INSERT INTO `tenants` (`room_number`, `tenant_name`, `password`, `balance`, `status`) VALUES
('101A', 'TRINIDAD, ALFONZO GABRYL D', '123', 5000, 'UNPAID'),
('102', 'DOMING, MARY GRACE D.', '123', 5000, 'UNPAID');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `complaints`
--
ALTER TABLE `complaints`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `complaints`
--
ALTER TABLE `complaints`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
