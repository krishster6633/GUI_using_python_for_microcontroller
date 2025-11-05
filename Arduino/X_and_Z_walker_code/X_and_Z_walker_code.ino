const int out_pin_0 = A0;
//const int out_pin_1 =A1;  
char out_pin_index; // Toggle between 0 and 1
                  // Setting output pin
int i = 0;
int ii=0;
int iii =0;
int j = 0;
int amp = 4095;
double f = 200.0;
double df;
int b = (amp + 1);
int ftest;
double freq = 0;
char ser[10];//an array of size of 10
char sernum[4];//an array of size of 4
char serf[4];//an array of size of 4
void setup() {

    //only runs once in the program

    Serial.begin(9600);
    analogWriteResolution(12); // setting analog write resolution to 12 bits (0 - 4095)
    analogReadResolution(12);  // setting analog read resolution to 12 bits (0 - 4095)   
}

void loop() {
  if (Serial.available() > 0) {
        // Read the incoming byte:
        ser[0] = Serial.read();

//repeats continuosly throughout the programme

    if(ser[0] == 'Z'){
      out_pin_index = out_pin_0; // Toggle between 0 and 1
        }
    //else{
      //out_pin_index = out_pin_1;
        //}

      if (ser[1] == 'U'){//if the chara in 0th position in the array is U perform  the following loop
          
        for(i=0; i<b; i++){ //the loop runs from i=0 to (b-1)(increasing)
           analogWrite(out_pin_index,2*i);//A0 gives output signal with specified duty cycle until the next call to analogWrite() to update the duty cycle value.
           delayMicroseconds(df);//The loop is repeated with a delay of df
          }
          }
      if (ser[1] == 'D'){//if the chara in 0th position in the array is D perform  the following loop(decreasing)
           for(i=0; i<b; i++){//the loop runs from i=0 to (b-1)
           analogWrite(out_pin_index,2*(b-i));//A0 gives output signal with specified duty cycle of  until the next call to analogWrite() to update the duty cycle value.
           delayMicroseconds(df);
           }
           }
      if(ser[1] == 'V'){
        for(i=0;i<b; i++){
           analogWrite(out_pin_index,2*(i));//A0 gives output signal with specified duty cycle of  until the next call to analogWrite() to update the duty cycle value.
        delayMicroseconds(df);
        }
        ser[1] = 'S';
        }
      if(ser[1] == 'E'){
        for(i=0;i<b; i++){
           analogWrite(out_pin_index,2*(b-i));//A0 gives output signal with specified duty cycle of  until the next call to analogWrite() to update the duty cycle value.
        delayMicroseconds(df);
        }
        }
      else{
        analogWrite(out_pin_index,0);  //for any other chara output will be 0(y=0)
          }
  }
  
//Main
//read U or D or stop
//Mainend


        
  j=1;
  while (Serial.available()>0){//READ THE INCOMING BYTE
        ser[j] = Serial.read();//j is the position of chara in ser array, reads the array in serial port chara by chara from 1st position
        j=j+1;
        
  if (Serial.available()==0){//if the buffer is empty currently
          
        for (ii=1; ii<=3; ii++){
          sernum[ii]=ser[ii+1];//read from 2nd  position to 5th position(reads given amplitude in 4 digit)
          serf[ii]=ser[ii+6];  //read from 7th to 10th position(reads given frequency in 3 digits)
//          Serial.println (ser[ii+1]);  
          }

          
          
  b = atoi(sernum);
  f = atoi(serf);
  df=(1000000/(f*b))-1.363;
  Serial.print (ser[0]);Serial.print ("   ");Serial.print (ser[1]);Serial.print ("   "); Serial.print (b);Serial.print ("   ");Serial.print (f);Serial.print ("   ");Serial.println (df);
          
        }
        }
        
   }

