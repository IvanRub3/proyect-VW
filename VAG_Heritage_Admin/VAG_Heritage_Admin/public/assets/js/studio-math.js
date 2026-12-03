/* Independent mathematical functions, also usable in Node tests. */
const StudioMath=Object.freeze({
 energy(km,liters,fuelPrice,kwh,electricPrice){return {combustion:km*liters*fuelPrice/100,electric:km*kwh*electricPrice/100}},
 loan(price,deposit,months,annualRate){const principal=price-deposit,r=annualRate/1200;return {principal,deposit,months,monthly:r?principal*r/(-Math.expm1(-months*Math.log1p(r))):principal/months}}
});
if(typeof module!=='undefined'&&module.exports)module.exports=StudioMath;
