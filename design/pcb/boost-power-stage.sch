<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE eagle SYSTEM "eagle.dtd">
<eagle version="9.6.2">
  <drawing>
    <layers>
      <layer number="91" name="Nets" color="2" fill="1" visible="yes" active="yes" />
      <layer number="92" name="Busses" color="7" fill="1" visible="yes" active="yes" />
      <layer number="93" name="Pins" color="7" fill="1" visible="yes" active="yes" />
      <layer number="94" name="Symbols" color="7" fill="1" visible="yes" active="yes" />
      <layer number="95" name="Names" color="7" fill="1" visible="yes" active="yes" />
      <layer number="96" name="Values" color="7" fill="1" visible="yes" active="yes" />
      <layer number="97" name="Info" color="7" fill="1" visible="yes" active="yes" />
    </layers>
    <schematic>
      <libraries>
        <library name="PASCAR">
          <packages />
          <symbols>
            <symbol name="INDUCTOR">
              <pin name="1" x="-10" y="0" length="point" direction="pas" rot="R0" visible="off" />
              <pin name="2" x="10" y="0" length="point" direction="pas" rot="R180" visible="off" />
              <wire x1="-10" y1="0" x2="-6" y2="0" width="0.254" layer="94" />
              <wire x1="6" y1="0" x2="10" y2="0" width="0.254" layer="94" />
              <wire x1="-6" y1="0" x2="-3" y2="0" width="0.254" layer="94" curve="-180" />
              <wire x1="-3" y1="0" x2="0" y2="0" width="0.254" layer="94" curve="-180" />
              <wire x1="0" y1="0" x2="3" y2="0" width="0.254" layer="94" curve="-180" />
              <wire x1="3" y1="0" x2="6" y2="0" width="0.254" layer="94" curve="-180" />
              <text x="2" y="9" size="1.8" layer="95">&gt;NAME</text>
              <text x="2" y="6.5" size="1.5" layer="96">&gt;VALUE</text>
            </symbol>
            <symbol name="CAP">
              <pin name="P" x="0" y="10" length="point" direction="pas" rot="R270" visible="off" />
              <pin name="N" x="0" y="-10" length="point" direction="pas" rot="R90" visible="off" />
              <wire x1="0" y1="-10" x2="0" y2="-1" width="0.254" layer="94" />
              <wire x1="-3" y1="-1" x2="3" y2="-1" width="0.254" layer="94" />
              <wire x1="0" y1="10" x2="0" y2="1" width="0.254" layer="94" />
              <wire x1="-3" y1="1" x2="3" y2="1" width="0.254" layer="94" />
              <text x="2" y="9" size="1.8" layer="95">&gt;NAME</text>
              <text x="2" y="6.5" size="1.5" layer="96">&gt;VALUE</text>
            </symbol>
            <symbol name="NMOS">
              <pin name="D" x="0" y="10" length="point" direction="pas" rot="R270" visible="off" />
              <pin name="S" x="0" y="-10" length="point" direction="pas" rot="R90" visible="off" />
              <pin name="G" x="-10" y="0" length="point" direction="pas" rot="R0" visible="off" />
              <wire x1="0" y1="10" x2="0" y2="4" width="0.254" layer="94" />
              <wire x1="0" y1="4" x2="-2" y2="4" width="0.254" layer="94" />
              <wire x1="-2" y1="4" x2="-2" y2="-4" width="0.254" layer="94" />
              <wire x1="-2" y1="-4" x2="0" y2="-4" width="0.254" layer="94" />
              <wire x1="0" y1="-4" x2="0" y2="-10" width="0.254" layer="94" />
              <wire x1="-4" y1="-3" x2="-4" y2="3" width="0.254" layer="94" />
              <wire x1="-10" y1="0" x2="-4" y2="0" width="0.254" layer="94" />
              <text x="1" y="5" size="1.3" layer="94">D</text>
              <text x="1" y="-6" size="1.3" layer="94">S</text>
              <text x="-8" y="1" size="1.3" layer="94">G</text>
              <text x="2" y="9" size="1.8" layer="95">&gt;NAME</text>
              <text x="2" y="6.5" size="1.5" layer="96">&gt;VALUE</text>
            </symbol>
          </symbols>
          <devicesets>
            <deviceset name="INDUCTOR" uservalue="yes">
              <gates>
                <gate name="G1" symbol="INDUCTOR" x="0" y="0" />
              </gates>
              <devices>
                <device name="">
                  <technologies>
                    <technology name="" />
                  </technologies>
                </device>
              </devices>
            </deviceset>
            <deviceset name="CAP" uservalue="yes">
              <gates>
                <gate name="G1" symbol="CAP" x="0" y="0" />
              </gates>
              <devices>
                <device name="">
                  <technologies>
                    <technology name="" />
                  </technologies>
                </device>
              </devices>
            </deviceset>
            <deviceset name="NMOS" uservalue="yes">
              <gates>
                <gate name="G1" symbol="NMOS" x="0" y="0" />
              </gates>
              <devices>
                <device name="">
                  <technologies>
                    <technology name="" />
                  </technologies>
                </device>
              </devices>
            </deviceset>
          </devicesets>
        </library>
      </libraries>
      <attributes />
      <variantdefs />
      <classes>
        <class number="0" name="default" width="0" drill="0" />
      </classes>
      <parts>
        <part name="C1" library="PASCAR" deviceset="CAP" device="" value="Input bank TBD" />
        <part name="L1" library="PASCAR" deviceset="INDUCTOR" device="" value="100 uH nominal" />
        <part name="Q1" library="PASCAR" deviceset="NMOS" device="" value="Low side" />
        <part name="Q2" library="PASCAR" deviceset="NMOS" device="" value="Rectifier" />
        <part name="C2" library="PASCAR" deviceset="CAP" device="" value="Output bank TBD" />
      </parts>
      <sheets>
        <sheet>
          <plain>
            <text x="5" y="110" size="3" layer="97">PASCAR   |   Synchronous boost power stage</text>
            <text x="5" y="103" size="2" layer="97">Design review only. Gate nets are external driver interfaces. PGND is the floating power return.</text>
            <text x="5" y="10" size="2" layer="97">External sheets required: charge inhibit, isolation switches, fault clamp, controller and telemetry.</text>
          </plain>
          <instances>
            <instance part="C1" gate="G1" x="25" y="50" />
            <instance part="L1" gate="G1" x="50" y="65" />
            <instance part="Q1" gate="G1" x="85" y="40" />
            <instance part="Q2" gate="G1" x="105" y="80" />
            <instance part="C2" gate="G1" x="145" y="75" />
          </instances>
          <busses />
          <nets>
            <net name="PV_PROTECTED" class="0">
              <segment>
                <wire x1="5" y1="65" x2="25" y2="65" width="0.254" layer="91" />
                <wire x1="25" y1="65" x2="40" y2="65" width="0.254" layer="91" />
                <wire x1="25" y1="65" x2="25" y2="60" width="0.254" layer="91" />
                <pinref part="C1" gate="G1" pin="P" />
                <pinref part="L1" gate="G1" pin="1" />
                <junction x="25" y="65" />
                <label x="5" y="65" size="1.8" layer="95" />
              </segment>
            </net>
            <net name="SW" class="0">
              <segment>
                <wire x1="60" y1="65" x2="85" y2="65" width="0.254" layer="91" />
                <wire x1="85" y1="65" x2="105" y2="65" width="0.254" layer="91" />
                <wire x1="105" y1="65" x2="105" y2="70" width="0.254" layer="91" />
                <wire x1="85" y1="65" x2="85" y2="50" width="0.254" layer="91" />
                <pinref part="L1" gate="G1" pin="2" />
                <pinref part="Q1" gate="G1" pin="D" />
                <pinref part="Q2" gate="G1" pin="S" />
                <junction x="85" y="65" />
                <label x="68" y="65" size="1.8" layer="95" />
              </segment>
            </net>
            <net name="BUS_INTERNAL" class="0">
              <segment>
                <wire x1="105" y1="90" x2="105" y2="95" width="0.254" layer="91" />
                <wire x1="105" y1="95" x2="145" y2="95" width="0.254" layer="91" />
                <wire x1="145" y1="95" x2="165" y2="95" width="0.254" layer="91" />
                <wire x1="145" y1="95" x2="145" y2="85" width="0.254" layer="91" />
                <pinref part="Q2" gate="G1" pin="D" />
                <pinref part="C2" gate="G1" pin="P" />
                <junction x="145" y="95" />
                <label x="145" y="95" size="1.8" layer="95" />
              </segment>
            </net>
            <net name="PGND" class="0">
              <segment>
                <wire x1="25" y1="40" x2="25" y2="20" width="0.254" layer="91" />
                <wire x1="25" y1="20" x2="85" y2="20" width="0.254" layer="91" />
                <wire x1="85" y1="20" x2="145" y2="20" width="0.254" layer="91" />
                <wire x1="145" y1="20" x2="145" y2="65" width="0.254" layer="91" />
                <wire x1="85" y1="30" x2="85" y2="20" width="0.254" layer="91" />
                <pinref part="Q1" gate="G1" pin="S" />
                <pinref part="C1" gate="G1" pin="N" />
                <pinref part="C2" gate="G1" pin="N" />
                <junction x="85" y="20" />
                <label x="40" y="20" size="1.8" layer="95" />
              </segment>
            </net>
            <net name="LO_GATE" class="0">
              <segment>
                <wire x1="60" y1="40" x2="75" y2="40" width="0.254" layer="91" />
                <pinref part="Q1" gate="G1" pin="G" />
                <label x="60" y="40" size="1.8" layer="95" />
              </segment>
            </net>
            <net name="HO_GATE" class="0">
              <segment>
                <wire x1="80" y1="80" x2="95" y2="80" width="0.254" layer="91" />
                <pinref part="Q2" gate="G1" pin="G" />
                <label x="80" y="80" size="1.8" layer="95" />
              </segment>
            </net>
          </nets>
        </sheet>
      </sheets>
    </schematic>
  </drawing>
</eagle>