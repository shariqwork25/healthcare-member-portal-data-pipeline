SELECT MemberID, COUNT(*) AS TotalClaims,
SUM(TotalAmount) AS TotalPaid
FROM CLAIMS_ANALYTICS
GROUP BY MemberID;