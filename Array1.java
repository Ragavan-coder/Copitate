import  java.util.*;
public class Array1{
    public static void main(String[] args){
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int a[]  = new int [n];
        for(int i = 0; i<n;i++){
            a[i] = sc.nextInt();
        }
        // int mx  =  a[0];
        // for(int i = 1; i<n;i++){
        //     if(mx < a[i]){
        //        mx =a[i];
        //     }
        // }
        // System.out.print(mx);
        // int min = a[0];
        // for(int i = 1 ; i<n ;i++){
        //     if(min > a[i]){
        //         min = a[i];
        //     }
        // }
        // System.out.print(min);
        // int sum = 0 ; 
        // for(int i = 0;i<n ;i++){
        //     sum+=a[i];
        // }
        // System.out.print(sum);
        // int e = 0 , o = 0;
        // for(int i = 0 ; i<n ;i++){
        //     if(a[i]%2 == 0){
        //         e++;
        //     }
        //     else{
        //         o++;
        //     }
        // }
        // System.out.print(e +" " +o);
        // int s = 0 , end = a.length - 1;
        // int temp ;
        // while(s<end){
        //     temp = a[s];
        //     a[s] = a[end];
        //     a[end ] = temp;
        //     s++;
        //     end--;
        // } 
        // for(int i : a){
        //     System.out.print(i+" ");
        // }
        // int l = Integer.MIN_VALUE;
        // int s = Integer.MIN_VALUE;
        // for(int i = 0 ; i<n;i++){
        //     if(a[i]>l){
        //         s = l;
        //         l = a[i];
        //     }
        //     else if(a[i] > s && a[i] != l){
        //           s = a[i];
        //     }
        // }
        // System.out.print(s);
        // int secomd = Integer.MAX_VALUE , small =  Integer.MAX_VALUE;
        // for(int i = 0 ; i<n;i++){
        //     if(a[i] < small){
        //         secomd = small;
        //         small = a[i];
        //     }
        //     else if(a[i] < secomd && a[i]!=small){
        //         secomd = a[i];
        //     }
        // }
        // System.out.print(secomd);
    //     int max = Integer.MIN_VALUE;
    //     for(int i = 0 ;i<n;i++){
    //         if(max<a[i]){
    //             max = a[i];
    //         }
    //     }
    //     int freq[] = new int [max+1];
    //     for(int i = 0 ;i<n;i++){
    //         //if(a[i]<=n){
    //              freq[a[i]]++;
    //         //}
    //     }
    //    for(int i : freq){
    //     System.out.print(i+" ");
    //    }      
    // 
    int temp[] = new int [n];
    int k = 0;
    for(int i = 0 ; i<n;i++){
        boolean entry = false;
        for(int j = 0 ;j<k;j++){
            if(a[i]==temp[j]){
                entry = true;
                break;
            }
        }
        if(entry == false){
            temp[k] = a[i];
            k++;
        }

    }
    for(int i : temp){
        System.out.print(i+" ");
    }
    }
}