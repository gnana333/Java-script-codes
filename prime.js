const num= format("Enter the number");
if (num>1){
	for (let i = 2;i<num;i++){
		if (num%i==0){
			console.log("It's not a prime number");
		}
		else{
			if (i==num-1){
				console.log("It's Prime Number");
			}
		}
	}
}
else{
	console.log("It's not a prime number");
}