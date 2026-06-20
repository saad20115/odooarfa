import xmlrpc.client

url = 'http://localhost:8069'
db = 'arafa_dev'
uid = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common').authenticate(db, 'admin', 'admin', {})
models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

# Fixed arch: NO t-call="website.layout" - the page controller handles that
new_arch = '''<t name="Home" t-name="website.homepage">
    <t t-call="website.layout">
        <t t-set="pageName" t-value="'homepage'"/>
        <div id="wrap" class="oe_structure oe_empty">

            <section class="arafa-hero s_cover pt0 pb0" style="min-height: 90vh; position: relative; overflow: hidden; background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%);">
                <div style="position: absolute; inset: 0; background: url(https://images.unsplash.com/photo-1541888946425-d81bb19240f5?w=1920&amp;q=80) center/cover no-repeat; opacity: 0.25;"/>
                <div class="container position-relative" style="z-index: 2; padding-top: 160px; padding-bottom: 120px;">
                    <div class="row align-items-center">
                        <div class="col-lg-7 arafa-fade-up">
                            <span style="display: inline-block; background: rgba(37,99,235,0.15); color: #60A5FA; padding: 8px 20px; border-radius: 50px; font-size: 13px; font-weight: 600; letter-spacing: 1px; text-transform: uppercase; margin-bottom: 24px;">Since 2005 &#8212; Trusted by Thousands</span>
                            <h1 style="color: #ffffff; font-size: 52px; font-weight: 800; line-height: 1.15; margin-bottom: 24px;">
                                Building <span style="color: #2563EB;">Tomorrow&#8217;s</span><br/>
                                Landmarks Today
                            </h1>
                            <p style="color: #CBD5E1; font-size: 18px; line-height: 1.8; margin-bottom: 36px; max-width: 540px;">
                                We deliver world-class construction, project management, and engineering solutions. From concept to completion &#8212; precision, quality, and innovation in every build.
                            </p>
                            <div class="d-flex gap-3 flex-wrap">
                                <a href="/contactus" class="btn btn-primary btn-lg" style="padding: 14px 36px; font-weight: 600; font-size: 16px; border-radius: 10px;">Start Your Project</a>
                                <a href="#services" class="btn" style="padding: 14px 36px; font-weight: 600; font-size: 16px; border-radius: 10px; border: 2px solid rgba(255,255,255,0.3); color: #fff;">Our Services</a>
                            </div>
                        </div>
                        <div class="col-lg-5 d-none d-lg-block arafa-fade-right arafa-delay-2">
                            <div style="position: relative;">
                                <div style="background: linear-gradient(135deg, #2563EB, #34D399); border-radius: 24px; padding: 6px;">
                                    <img src="https://images.unsplash.com/photo-1504307651254-35680f356dfd?w=600&amp;q=80" alt="ARFA Construction Project" style="width: 100%; border-radius: 20px; display: block;"/>
                                </div>
                                <div style="position: absolute; bottom: -20px; left: -20px; background: #ffffff; border-radius: 16px; padding: 20px 28px; box-shadow: 0 20px 60px rgba(0,0,0,0.15);">
                                    <div style="display: flex; align-items: center; gap: 12px;">
                                        <div style="width: 48px; height: 48px; background: linear-gradient(135deg, #2563EB, #34D399); border-radius: 12px; display: flex; align-items: center; justify-content: center;">
                                            <span style="color: #fff; font-size: 20px; font-weight: 800;">&#10003;</span>
                                        </div>
                                        <div>
                                            <div style="font-size: 22px; font-weight: 800; color: #0F172A;">500+</div>
                                            <div style="font-size: 13px; color: #64748B;">Projects Completed</div>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </section>

            <section style="background: #ffffff; padding: 60px 0 80px;">
                <div class="container">
                    <div class="row text-center">
                        <div class="col-6 col-md-3 mb-4 mb-md-0 arafa-fade-up arafa-delay-1">
                            <div class="arafa-counter" data-target="500" data-suffix="+" style="font-size: 42px; font-weight: 800; color: #2563EB;">0</div>
                            <div style="font-size: 15px; font-weight: 500; color: #64748B; margin-top: 4px;">Projects Delivered</div>
                        </div>
                        <div class="col-6 col-md-3 mb-4 mb-md-0 arafa-fade-up arafa-delay-2">
                            <div class="arafa-counter" data-target="18" data-suffix="+" style="font-size: 42px; font-weight: 800; color: #B45309;">0</div>
                            <div style="font-size: 15px; font-weight: 500; color: #64748B; margin-top: 4px;">Years Experience</div>
                        </div>
                        <div class="col-6 col-md-3 arafa-fade-up arafa-delay-3">
                            <div class="arafa-counter" data-target="120" data-suffix="+" style="font-size: 42px; font-weight: 800; color: #34D399;">0</div>
                            <div style="font-size: 15px; font-weight: 500; color: #64748B; margin-top: 4px;">Expert Engineers</div>
                        </div>
                        <div class="col-6 col-md-3 arafa-fade-up arafa-delay-4">
                            <div class="arafa-counter" data-target="98" data-suffix="%" style="font-size: 42px; font-weight: 800; color: #0F172A;">0</div>
                            <div style="font-size: 15px; font-weight: 500; color: #64748B; margin-top: 4px;">Client Satisfaction</div>
                        </div>
                    </div>
                </div>
            </section>

            <section id="services" style="background: #F8FAFC; padding: 100px 0;">
                <div class="container">
                    <div class="row justify-content-center text-center mb-5 arafa-fade-up">
                        <div class="col-lg-7">
                            <span style="display: inline-block; background: rgba(37,99,235,0.1); color: #2563EB; padding: 6px 18px; border-radius: 50px; font-size: 12px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; margin-bottom: 16px;">What We Do</span>
                            <h2 style="font-size: 38px; font-weight: 800; color: #0F172A; margin-bottom: 16px;">Comprehensive Construction Solutions</h2>
                            <p style="font-size: 17px; color: #64748B; line-height: 1.7;">From groundbreaking to ribbon-cutting, we offer a full spectrum of construction and engineering services.</p>
                        </div>
                    </div>
                    <div class="row g-4">
                        <div class="col-lg-4 col-md-6 arafa-fade-up arafa-delay-1">
                            <div style="background: #ffffff; border-radius: 16px; padding: 36px 28px; height: 100%; transition: all 0.4s ease; box-shadow: 0 4px 20px rgba(0,0,0,0.04); border: 1px solid #F1F5F9;" class="arafa-hover-lift">
                                <div style="width: 56px; height: 56px; background: linear-gradient(135deg, #2563EB, #3B82F6); border-radius: 14px; margin-bottom: 24px;"/>
                                <h3 style="font-size: 20px; font-weight: 700; color: #0F172A; margin-bottom: 12px;">General Contracting</h3>
                                <p style="font-size: 15px; color: #64748B; line-height: 1.7; margin-bottom: 0;">End-to-end construction of commercial, residential, and industrial projects with certified quality standards.</p>
                            </div>
                        </div>
                        <div class="col-lg-4 col-md-6 arafa-fade-up arafa-delay-2">
                            <div style="background: #ffffff; border-radius: 16px; padding: 36px 28px; height: 100%; transition: all 0.4s ease; box-shadow: 0 4px 20px rgba(0,0,0,0.04); border: 1px solid #F1F5F9;" class="arafa-hover-lift">
                                <div style="width: 56px; height: 56px; background: linear-gradient(135deg, #B45309, #D97706); border-radius: 14px; margin-bottom: 24px;"/>
                                <h3 style="font-size: 20px; font-weight: 700; color: #0F172A; margin-bottom: 12px;">Interior Finishing</h3>
                                <p style="font-size: 15px; color: #64748B; line-height: 1.7; margin-bottom: 0;">Premium interior and exterior finishing solutions that elevate spaces and exceed expectations.</p>
                            </div>
                        </div>
                        <div class="col-lg-4 col-md-6 arafa-fade-up arafa-delay-3">
                            <div style="background: #ffffff; border-radius: 16px; padding: 36px 28px; height: 100%; transition: all 0.4s ease; box-shadow: 0 4px 20px rgba(0,0,0,0.04); border: 1px solid #F1F5F9;" class="arafa-hover-lift">
                                <div style="width: 56px; height: 56px; background: linear-gradient(135deg, #34D399, #10B981); border-radius: 14px; margin-bottom: 24px;"/>
                                <h3 style="font-size: 20px; font-weight: 700; color: #0F172A; margin-bottom: 12px;">Project Management</h3>
                                <p style="font-size: 15px; color: #64748B; line-height: 1.7; margin-bottom: 0;">Expert planning, scheduling, and oversight to deliver your project on-time and within budget.</p>
                            </div>
                        </div>
                        <div class="col-lg-4 col-md-6 arafa-fade-up arafa-delay-1">
                            <div style="background: #ffffff; border-radius: 16px; padding: 36px 28px; height: 100%; transition: all 0.4s ease; box-shadow: 0 4px 20px rgba(0,0,0,0.04); border: 1px solid #F1F5F9;" class="arafa-hover-lift">
                                <div style="width: 56px; height: 56px; background: linear-gradient(135deg, #6366F1, #818CF8); border-radius: 14px; margin-bottom: 24px;"/>
                                <h3 style="font-size: 20px; font-weight: 700; color: #0F172A; margin-bottom: 12px;">MEP Engineering</h3>
                                <p style="font-size: 15px; color: #64748B; line-height: 1.7; margin-bottom: 0;">Mechanical, electrical, and plumbing systems designed and installed by certified engineers.</p>
                            </div>
                        </div>
                        <div class="col-lg-4 col-md-6 arafa-fade-up arafa-delay-2">
                            <div style="background: #ffffff; border-radius: 16px; padding: 36px 28px; height: 100%; transition: all 0.4s ease; box-shadow: 0 4px 20px rgba(0,0,0,0.04); border: 1px solid #F1F5F9;" class="arafa-hover-lift">
                                <div style="width: 56px; height: 56px; background: linear-gradient(135deg, #EC4899, #F472B6); border-radius: 14px; margin-bottom: 24px;"/>
                                <h3 style="font-size: 20px; font-weight: 700; color: #0F172A; margin-bottom: 12px;">Architectural Design</h3>
                                <p style="font-size: 15px; color: #64748B; line-height: 1.7; margin-bottom: 0;">Innovative architectural concepts that blend aesthetics, functionality, and structural integrity.</p>
                            </div>
                        </div>
                        <div class="col-lg-4 col-md-6 arafa-fade-up arafa-delay-3">
                            <div style="background: #ffffff; border-radius: 16px; padding: 36px 28px; height: 100%; transition: all 0.4s ease; box-shadow: 0 4px 20px rgba(0,0,0,0.04); border: 1px solid #F1F5F9;" class="arafa-hover-lift">
                                <div style="width: 56px; height: 56px; background: linear-gradient(135deg, #F59E0B, #FBBF24); border-radius: 14px; margin-bottom: 24px;"/>
                                <h3 style="font-size: 20px; font-weight: 700; color: #0F172A; margin-bottom: 12px;">Safety Consulting</h3>
                                <p style="font-size: 15px; color: #64748B; line-height: 1.7; margin-bottom: 0;">Comprehensive health and safety programs ensuring zero-incident worksites across all projects.</p>
                            </div>
                        </div>
                    </div>
                </div>
            </section>

            <section style="background: #ffffff; padding: 100px 0;">
                <div class="container">
                    <div class="row align-items-center">
                        <div class="col-lg-6 mb-5 mb-lg-0 arafa-fade-left">
                            <div style="position: relative;">
                                <img src="https://images.unsplash.com/photo-1503387762-592deb58ef4e?w=600&amp;q=80" alt="ARFA Team" style="border-radius: 20px; width: 100%; box-shadow: 0 24px 64px rgba(0,0,0,0.1);"/>
                                <div style="position: absolute; bottom: -24px; right: -16px; background: #2563EB; color: #fff; border-radius: 16px; padding: 24px 28px; box-shadow: 0 16px 48px rgba(37,99,235,0.3);">
                                    <div style="font-size: 32px; font-weight: 800;">18+</div>
                                    <div style="font-size: 14px; opacity: 0.85;">Years of Excellence</div>
                                </div>
                            </div>
                        </div>
                        <div class="col-lg-6 arafa-fade-right">
                            <div style="padding-left: 24px;">
                                <span style="display: inline-block; background: rgba(37,99,235,0.1); color: #2563EB; padding: 6px 18px; border-radius: 50px; font-size: 12px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; margin-bottom: 16px;">About ARFA</span>
                                <h2 style="font-size: 36px; font-weight: 800; color: #0F172A; margin-bottom: 20px;">Engineering Excellence, Delivered with Integrity</h2>
                                <p style="font-size: 16px; color: #64748B; line-height: 1.8; margin-bottom: 28px;">ARFA Construction is a leading construction and engineering firm specializing in commercial, residential, and infrastructure projects. With a proven track record of delivering complex projects on time and within budget.</p>
                                <div class="d-flex align-items-start mb-3">
                                    <div style="width: 36px; height: 36px; min-width: 36px; background: rgba(52,211,153,0.15); border-radius: 10px; display: flex; align-items: center; justify-content: center; margin-right: 16px;"><span style="color: #34D399; font-weight: 700;">&#10003;</span></div>
                                    <div><div style="font-weight: 600; color: #0F172A;">On-Time Delivery Guarantee</div><div style="font-size: 14px; color: #94A3B8;">We commit to deadlines and deliver every single time.</div></div>
                                </div>
                                <div class="d-flex align-items-start mb-3">
                                    <div style="width: 36px; height: 36px; min-width: 36px; background: rgba(52,211,153,0.15); border-radius: 10px; display: flex; align-items: center; justify-content: center; margin-right: 16px;"><span style="color: #34D399; font-weight: 700;">&#10003;</span></div>
                                    <div><div style="font-weight: 600; color: #0F172A;">ISO-Certified Quality Standards</div><div style="font-size: 14px; color: #94A3B8;">Every project meets international quality and safety benchmarks.</div></div>
                                </div>
                                <div class="d-flex align-items-start mb-4">
                                    <div style="width: 36px; height: 36px; min-width: 36px; background: rgba(52,211,153,0.15); border-radius: 10px; display: flex; align-items: center; justify-content: center; margin-right: 16px;"><span style="color: #34D399; font-weight: 700;">&#10003;</span></div>
                                    <div><div style="font-weight: 600; color: #0F172A;">Sustainable Green Building</div><div style="font-size: 14px; color: #94A3B8;">Eco-conscious construction with LEED-ready practices.</div></div>
                                </div>
                                <a href="/about-us" class="btn btn-primary" style="padding: 12px 32px; font-weight: 600; border-radius: 10px;">Learn More About Us</a>
                            </div>
                        </div>
                    </div>
                </div>
            </section>

            <section style="background: #F8FAFC; padding: 100px 0;">
                <div class="container">
                    <div class="row justify-content-center text-center mb-5 arafa-fade-up">
                        <div class="col-lg-7">
                            <span style="display: inline-block; background: rgba(180,83,9,0.1); color: #B45309; padding: 6px 18px; border-radius: 50px; font-size: 12px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; margin-bottom: 16px;">Our Portfolio</span>
                            <h2 style="font-size: 38px; font-weight: 800; color: #0F172A; margin-bottom: 16px;">Featured Projects</h2>
                            <p style="font-size: 17px; color: #64748B; line-height: 1.7;">A showcase of our finest work delivering iconic structures across multiple sectors.</p>
                        </div>
                    </div>
                    <div class="row g-4">
                        <div class="col-lg-6 arafa-fade-up arafa-delay-1">
                            <div style="position: relative; border-radius: 20px; overflow: hidden; box-shadow: 0 8px 32px rgba(0,0,0,0.08);" class="arafa-hover-lift">
                                <img src="https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?w=700&amp;q=80" alt="Tower" style="width: 100%; height: 380px; object-fit: cover; display: block;"/>
                                <div style="position: absolute; bottom: 0; left: 0; right: 0; background: linear-gradient(0deg, rgba(15,23,42,0.9) 0%, transparent 100%); padding: 32px;">
                                    <span style="display: inline-block; background: #2563EB; color: #fff; padding: 4px 14px; border-radius: 6px; font-size: 12px; font-weight: 600; text-transform: uppercase; margin-bottom: 10px;">Commercial</span>
                                    <h3 style="color: #fff; font-size: 22px; font-weight: 700; margin-bottom: 4px;">Azure Business Tower</h3>
                                    <p style="color: #CBD5E1; font-size: 14px; margin-bottom: 0;">35-story mixed-use tower with modern office spaces.</p>
                                </div>
                            </div>
                        </div>
                        <div class="col-lg-6 arafa-fade-up arafa-delay-2">
                            <div style="position: relative; border-radius: 20px; overflow: hidden; box-shadow: 0 8px 32px rgba(0,0,0,0.08);" class="arafa-hover-lift">
                                <img src="https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=700&amp;q=80" alt="Villas" style="width: 100%; height: 380px; object-fit: cover; display: block;"/>
                                <div style="position: absolute; bottom: 0; left: 0; right: 0; background: linear-gradient(0deg, rgba(15,23,42,0.9) 0%, transparent 100%); padding: 32px;">
                                    <span style="display: inline-block; background: #B45309; color: #fff; padding: 4px 14px; border-radius: 6px; font-size: 12px; font-weight: 600; text-transform: uppercase; margin-bottom: 10px;">Residential</span>
                                    <h3 style="color: #fff; font-size: 22px; font-weight: 700; margin-bottom: 4px;">Palm Hills Villas</h3>
                                    <p style="color: #CBD5E1; font-size: 14px; margin-bottom: 0;">Luxury compound with 48 premium villas and gardens.</p>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="text-center mt-5 arafa-fade-up">
                        <a href="/contactus" class="btn btn-outline-primary" style="padding: 12px 32px; font-weight: 600; border-radius: 10px;">View All Projects</a>
                    </div>
                </div>
            </section>

            <section style="background: #ffffff; padding: 100px 0;">
                <div class="container">
                    <div class="row justify-content-center text-center mb-5 arafa-fade-up">
                        <div class="col-lg-7">
                            <span style="display: inline-block; background: rgba(52,211,153,0.1); color: #059669; padding: 6px 18px; border-radius: 50px; font-size: 12px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; margin-bottom: 16px;">Testimonials</span>
                            <h2 style="font-size: 38px; font-weight: 800; color: #0F172A;">What Our Clients Say</h2>
                        </div>
                    </div>
                    <div class="row g-4">
                        <div class="col-lg-4 arafa-fade-up arafa-delay-1">
                            <div style="background: #F8FAFC; border-radius: 16px; padding: 32px; height: 100%; border: 1px solid #F1F5F9;">
                                <div style="color: #F59E0B; font-size: 18px; margin-bottom: 16px;">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
                                <p style="font-size: 15px; color: #475569; line-height: 1.8; font-style: italic; margin-bottom: 24px;">&#8220;ARFA transformed our vision into a stunning commercial complex. Their attention to detail and commitment to timelines was outstanding.&#8221;</p>
                                <div class="d-flex align-items-center">
                                    <div style="width: 48px; height: 48px; background: linear-gradient(135deg, #2563EB, #3B82F6); border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 14px;"><span style="color: #fff; font-weight: 700; font-size: 18px;">A</span></div>
                                    <div><div style="font-weight: 600; color: #0F172A; font-size: 15px;">Ahmed Al-Rashid</div><div style="font-size: 13px; color: #94A3B8;">CEO, Rashid Developments</div></div>
                                </div>
                            </div>
                        </div>
                        <div class="col-lg-4 arafa-fade-up arafa-delay-2">
                            <div style="background: #F8FAFC; border-radius: 16px; padding: 32px; height: 100%; border: 1px solid #F1F5F9;">
                                <div style="color: #F59E0B; font-size: 18px; margin-bottom: 16px;">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
                                <p style="font-size: 15px; color: #475569; line-height: 1.8; font-style: italic; margin-bottom: 24px;">&#8220;We partnered with ARFA for our hospital expansion. The professionalism and quality of work exceeded all expectations.&#8221;</p>
                                <div class="d-flex align-items-center">
                                    <div style="width: 48px; height: 48px; background: linear-gradient(135deg, #B45309, #D97706); border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 14px;"><span style="color: #fff; font-weight: 700; font-size: 18px;">S</span></div>
                                    <div><div style="font-weight: 600; color: #0F172A; font-size: 15px;">Sarah Mitchell</div><div style="font-size: 13px; color: #94A3B8;">Director, MedCity Healthcare</div></div>
                                </div>
                            </div>
                        </div>
                        <div class="col-lg-4 arafa-fade-up arafa-delay-3">
                            <div style="background: #F8FAFC; border-radius: 16px; padding: 32px; height: 100%; border: 1px solid #F1F5F9;">
                                <div style="color: #F59E0B; font-size: 18px; margin-bottom: 16px;">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
                                <p style="font-size: 15px; color: #475569; line-height: 1.8; font-style: italic; margin-bottom: 24px;">&#8220;From the architectural design to the final handover, ARFA delivered our dream villa with impeccable craftsmanship.&#8221;</p>
                                <div class="d-flex align-items-center">
                                    <div style="width: 48px; height: 48px; background: linear-gradient(135deg, #34D399, #10B981); border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-right: 14px;"><span style="color: #fff; font-weight: 700; font-size: 18px;">K</span></div>
                                    <div><div style="font-weight: 600; color: #0F172A; font-size: 15px;">Khalid Nasser</div><div style="font-size: 13px; color: #94A3B8;">Owner, Nasser Properties</div></div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </section>

            <section style="background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%); padding: 100px 0; position: relative; overflow: hidden;">
                <div style="position: absolute; top: -80px; right: -80px; width: 300px; height: 300px; background: rgba(37,99,235,0.08); border-radius: 50%;"/>
                <div style="position: absolute; bottom: -60px; left: -60px; width: 200px; height: 200px; background: rgba(52,211,153,0.08); border-radius: 50%;"/>
                <div class="container position-relative" style="z-index: 2;">
                    <div class="row justify-content-center text-center arafa-fade-up">
                        <div class="col-lg-8">
                            <h2 style="font-size: 40px; font-weight: 800; color: #ffffff; margin-bottom: 20px;">Ready to Build Something Extraordinary?</h2>
                            <p style="font-size: 18px; color: #94A3B8; line-height: 1.7; margin-bottom: 36px;">Get a free consultation with our engineering team. Let us turn your vision into a landmark.</p>
                            <div class="d-flex justify-content-center gap-3 flex-wrap">
                                <a href="/contactus" class="btn btn-primary btn-lg" style="padding: 16px 40px; font-weight: 600; font-size: 17px; border-radius: 12px;">Get Free Consultation</a>
                                <a href="tel:+966500000000" class="btn" style="padding: 16px 40px; font-weight: 600; font-size: 17px; border-radius: 12px; border: 2px solid rgba(255,255,255,0.2); color: #fff;">Call Us Now</a>
                            </div>
                        </div>
                    </div>
                </div>
            </section>

        </div>
    </t>
</t>'''

result = models.execute_kw(db, uid, 'admin', 'ir.ui.view', 'write', [[554], {'arch_db': new_arch}])
print(f"View 554 updated: {result}")

# Clear assets cache
try:
    attachments = models.execute_kw(db, uid, 'admin', 'ir.attachment', 'search', [[['url', 'like', '/web/assets/']]])
    if attachments:
        models.execute_kw(db, uid, 'admin', 'ir.attachment', 'unlink', [attachments])
        print(f"Cleared {len(attachments)} cached asset bundles")
except Exception as e:
    print(f"Cache clear note: {e}")
